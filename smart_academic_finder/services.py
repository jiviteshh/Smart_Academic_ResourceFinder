import requests
import xml.etree.ElementTree as ET
from django.conf import settings
import logging
from typing import List, Dict, Any
import time

logger = logging.getLogger(__name__)

class AcademicResourceService:
    """Service class to fetch academic resources from various APIs"""
    
    def __init__(self):
        self.google_api_key = settings.GOOGLE_API_KEY
        self.google_search_engine_id = settings.GOOGLE_SEARCH_ENGINE_ID
        self.youtube_api_key = settings.YOUTUBE_API_KEY
        self.hf_api_key = settings.HF_API_KEY

    def search_all_resources(self, query: str, resource_type: str = 'all') -> List[Dict[str, Any]]:
        """Search all available resources based on query and type"""
        all_results = []
        
        if resource_type in ['all', 'article']:
            # Search Google for articles
            google_results = self.search_google_articles(query)
            all_results.extend(google_results)
            
            # Search Semantic Scholar for papers
            semantic_results = self.search_semantic_scholar(query)
            all_results.extend(semantic_results)
        
        if resource_type in ['all', 'video']:
            # Search YouTube for videos
            youtube_results = self.search_youtube_videos(query)
            all_results.extend(youtube_results)
        
        if resource_type in ['all', 'paper']:
            # Search arXiv for papers
            arxiv_results = self.search_arxiv_papers(query)
            all_results.extend(arxiv_results)
        
        # Sort by relevance (you can implement custom scoring)
        return all_results[:20]  # Limit to 20 results

    def search_google_articles(self, query: str) -> List[Dict[str, Any]]:
        """Search Google Custom Search for academic articles"""
        if not self.google_api_key or not self.google_search_engine_id:
            return []
        
        try:
            params = {
                'key': self.google_api_key,
                'cx': self.google_search_engine_id,
                'q': f"{query} academic article research",
                'num': 5,
                'safe': 'active'
            }
            
            response = requests.get(settings.GOOGLE_SEARCH_URL, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            results = []
            
            for item in data.get('items', []):
                result = {
                    'title': item.get('title', ''),
                    'summary': item.get('snippet', ''),
                    'link': item.get('link', ''),
                    'source': 'Google Search',
                    'resource_type': 'article',
                    'created_at': None
                }
                results.append(result)
            
            return results
            
        except Exception as e:
            logger.error(f"Google Search API error: {str(e)}")
            return []

    def search_youtube_videos(self, query: str) -> List[Dict[str, Any]]:
        """Search YouTube for educational videos"""
        if not self.youtube_api_key:
            return []
        
        try:
            params = {
                'key': self.youtube_api_key,
                'part': 'snippet',
                'q': f"{query} lecture tutorial education",
                'type': 'video',
                'maxResults': 5,
                'order': 'relevance',
                'safeSearch': 'strict'
            }
            
            response = requests.get(settings.YOUTUBE_SEARCH_URL, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            results = []
            
            for item in data.get('items', []):
                snippet = item.get('snippet', {})
                video_id = item.get('id', {}).get('videoId', '')
                
                result = {
                    'title': snippet.get('title', ''),
                    'summary': snippet.get('description', '')[:200] + '...' if len(snippet.get('description', '')) > 200 else snippet.get('description', ''),
                    'link': f"https://www.youtube.com/watch?v={video_id}",
                    'source': f"YouTube - {snippet.get('channelTitle', 'Unknown')}",
                    'resource_type': 'video',
                    'created_at': snippet.get('publishedAt')
                }
                results.append(result)
            
            return results
            
        except Exception as e:
            logger.error(f"YouTube API error: {str(e)}")
            return []

    def search_arxiv_papers(self, query: str) -> List[Dict[str, Any]]:
        """Search arXiv for research papers"""
        try:
            params = {
                'search_query': f'all:{query}',
                'start': 0,
                'max_results': 5,
                'sortBy': 'relevance',
                'sortOrder': 'descending'
            }
            
            response = requests.get(settings.ARXIV_SEARCH_URL, params=params, timeout=10)
            response.raise_for_status()
            
            # Parse XML response
            root = ET.fromstring(response.content)
            namespace = {'atom': 'http://www.w3.org/2005/Atom'}
            
            results = []
            for entry in root.findall('atom:entry', namespace):
                title = entry.find('atom:title', namespace)
                summary = entry.find('atom:summary', namespace)
                link = entry.find('atom:id', namespace)
                published = entry.find('atom:published', namespace)
                
                # Get authors
                authors = []
                for author in entry.findall('atom:author', namespace):
                    name = author.find('atom:name', namespace)
                    if name is not None:
                        authors.append(name.text)
                
                result = {
                    'title': title.text if title is not None else '',
                    'summary': summary.text[:300] + '...' if summary is not None and len(summary.text) > 300 else (summary.text if summary is not None else ''),
                    'link': link.text if link is not None else '',
                    'source': f"arXiv - {', '.join(authors[:2])}" if authors else 'arXiv',
                    'resource_type': 'paper',
                    'created_at': published.text if published is not None else None
                }
                results.append(result)
            
            return results
            
        except Exception as e:
            logger.error(f"arXiv API error: {str(e)}")
            return []

    def search_semantic_scholar(self, query: str) -> List[Dict[str, Any]]:
        """Search Semantic Scholar for academic papers"""
        try:
            headers = {}
            params = {
                'query': query,
                'limit': 5,
                'fields': 'title,abstract,url,authors,year,venue'
            }
            
            response = requests.get(settings.SEMANTIC_SCHOLAR_URL, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            results = []
            
            for paper in data.get('data', []):
                authors = [author.get('name', '') for author in paper.get('authors', [])]
                
                result = {
                    'title': paper.get('title', ''),
                    'summary': paper.get('abstract', '')[:300] + '...' if paper.get('abstract') and len(paper.get('abstract', '')) > 300 else paper.get('abstract', ''),
                    'link': paper.get('url', ''),
                    'source': f"Semantic Scholar - {paper.get('venue', 'Unknown')}",
                    'resource_type': 'paper',
                    'created_at': paper.get('year')
                }
                results.append(result)
            
            return results
            
        except Exception as e:
            logger.error(f"Semantic Scholar API error: {str(e)}")
            return []

    def summarize_text(self, text: str) -> str:
        """Summarize text using Hugging Face API"""
        if not self.hf_api_key or not text:
            return text[:200] + '...' if len(text) > 200 else text
        
        try:
            headers = {
                'Authorization': f'Bearer {self.hf_api_key}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'inputs': text[:1000],  # Limit input length
                'parameters': {
                    'max_length': 150,
                    'min_length': 50,
                    'do_sample': False
                }
            }
            
            response = requests.post(settings.HUGGINGFACE_API_URL, headers=headers, json=payload, timeout=15)
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get('summary_text', text[:200] + '...')
            
            return text[:200] + '...' if len(text) > 200 else text
            
        except Exception as e:
            logger.error(f"Hugging Face API error: {str(e)}")
            return text[:200] + '...' if len(text) > 200 else text
