from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from .models import AcademicResource, Bookmark
from .services import AcademicResourceService
import logging

logger = logging.getLogger(__name__)

@login_required
def home(request):
    query = request.GET.get('q', '')
    filter_type = request.GET.get('type', 'all')
    page_number = request.GET.get('page', 1)
    
    context = {
        'query': query,
        'filter': filter_type,
        'results': [],
        'bookmarked_ids': [],
        'loading': False,
        'error': None
    }
    
    if request.user.is_authenticated:
        bookmarked_ids = list(
            Bookmark.objects.filter(user=request.user)
            .values_list('resource_id', flat=True)
        )
        context['bookmarked_ids'] = bookmarked_ids
    
    if query:
        context['loading'] = True
        try:
            service = AcademicResourceService()
            api_results = service.search_all_resources(query, filter_type)

            local_resources = AcademicResource.objects.filter(
                Q(title__icontains=query) | 
                Q(summary__icontains=query) |
                Q(source__icontains=query)
            )
            if filter_type != 'all':
                local_resources = local_resources.filter(resource_type=filter_type)
            
            local_results = []
            for resource in local_resources:
                local_results.append({
                    'id': resource.id,
                    'title': resource.title,
                    'summary': resource.summary,
                    'link': resource.link,
                    'source': resource.source,
                    'resource_type': resource.resource_type,
                    'created_at': resource.created_at,
                    'is_local': True
                })
            
            all_results = api_results + local_results
            paginator = Paginator(all_results, 12)
            page_obj = paginator.get_page(page_number)
            
            context.update({
                'results': page_obj,
                'loading': False,
                'has_results': len(all_results) > 0
            })

        except Exception as e:
            logger.error(f"Search error: {str(e)}")
            context.update({
                'loading': False,
                'error': 'An error occurred while searching. Please try again.',
                'results': [],
                'has_results': False
            })

    context.setdefault('has_results', False)
    return render(request, 'home.html', context)

@login_required
def bookmarks(request):
    user_bookmarks = Bookmark.objects.filter(user=request.user).select_related('resource')
    paginator = Paginator(user_bookmarks, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'bookmarks.html', {'bookmarks': page_obj})

@login_required
@require_POST
def add_bookmark(request):
    resource_id = request.POST.get('resource_id')
    
    if resource_id and resource_id.isdigit():
        resource = get_object_or_404(AcademicResource, id=resource_id)
        bookmark, created = Bookmark.objects.get_or_create(user=request.user, resource=resource)
        if created:
            messages.success(request, f'"{resource.title}" has been bookmarked!')
        else:
            messages.info(request, f'"{resource.title}" is already in your bookmarks.')
    else:
        title = request.POST.get('title', '')
        summary = request.POST.get('summary', '')
        link = request.POST.get('link', '')
        source = request.POST.get('source', '')
        resource_type = request.POST.get('resource_type', 'article')
        
        if title and link:
            resource, created = AcademicResource.objects.get_or_create(
                link=link,
                defaults={
                    'title': title,
                    'summary': summary,
                    'source': source,
                    'resource_type': resource_type
                }
            )
            bookmark, bookmark_created = Bookmark.objects.get_or_create(user=request.user, resource=resource)
            if bookmark_created:
                messages.success(request, f'"{resource.title}" has been bookmarked!')
            else:
                messages.info(request, f'"{resource.title}" is already in your bookmarks.')
        else:
            messages.error(request, 'Invalid resource data.')
    
    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
@require_POST
def remove_bookmark(request):
    resource_id = request.POST.get('resource_id')
    resource = get_object_or_404(AcademicResource, id=resource_id)
    try:
        bookmark = Bookmark.objects.get(user=request.user, resource=resource)
        bookmark.delete()
        messages.success(request, f'"{resource.title}" has been removed from bookmarks.')
    except Bookmark.DoesNotExist:
        messages.error(request, 'Bookmark not found.')
    
    return redirect(request.META.get('HTTP_REFERER', 'bookmarks'))

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

# Optional: Remove if unused
def search_view(request):
    return home(request)
