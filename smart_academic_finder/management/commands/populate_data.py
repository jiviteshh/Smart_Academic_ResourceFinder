from django.core.management.base import BaseCommand
from smart_academic_finder.models import AcademicResource

class Command(BaseCommand):
    help = 'Populate the database with sample academic resources'

    def handle(self, *args, **options):
        sample_resources = [
            {
                'title': 'Introduction to Machine Learning',
                'summary': 'A comprehensive guide to machine learning fundamentals, covering supervised and unsupervised learning algorithms, neural networks, and practical applications in data science.',
                'source': 'MIT OpenCourseWare',
                'link': 'https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-034-artificial-intelligence-fall-2010/',
                'resource_type': 'article'
            },
            {
                'title': 'Deep Learning Explained',
                'summary': 'An in-depth video series explaining deep learning concepts, from basic neural networks to advanced architectures like CNNs and RNNs.',
                'source': 'YouTube - 3Blue1Brown',
                'link': 'https://www.youtube.com/watch?v=aircAruvnKk',
                'resource_type': 'video'
            },
            {
                'title': 'Attention Is All You Need',
                'summary': 'The groundbreaking paper that introduced the Transformer architecture, revolutionizing natural language processing and machine learning.',
                'source': 'arXiv',
                'link': 'https://arxiv.org/abs/1706.03762',
                'resource_type': 'paper'
            },
            {
                'title': 'Python for Data Science',
                'summary': 'Complete tutorial covering Python libraries essential for data science including NumPy, Pandas, Matplotlib, and Scikit-learn.',
                'source': 'Kaggle Learn',
                'link': 'https://www.kaggle.com/learn/python',
                'resource_type': 'article'
            },
            {
                'title': 'Statistics Fundamentals',
                'summary': 'Video course covering essential statistical concepts for data analysis, hypothesis testing, and probability distributions.',
                'source': 'Khan Academy',
                'link': 'https://www.khanacademy.org/math/statistics-probability',
                'resource_type': 'video'
            },
            {
                'title': 'BERT: Pre-training of Deep Bidirectional Transformers',
                'summary': 'Research paper introducing BERT, a revolutionary approach to natural language understanding using bidirectional transformers.',
                'source': 'Google Research',
                'link': 'https://arxiv.org/abs/1810.04805',
                'resource_type': 'paper'
            },
            {
                'title': 'Web Development with Django',
                'summary': 'Comprehensive guide to building web applications with Django framework, covering models, views, templates, and deployment.',
                'source': 'Django Documentation',
                'link': 'https://docs.djangoproject.com/en/4.2/intro/tutorial01/',
                'resource_type': 'article'
            },
            {
                'title': 'React.js Complete Course',
                'summary': 'Full-length video tutorial covering React.js from basics to advanced concepts including hooks, context, and state management.',
                'source': 'freeCodeCamp',
                'link': 'https://www.youtube.com/watch?v=DLX62G4lc44',
                'resource_type': 'video'
            },
            {
                'title': 'Quantum Computing: An Applied Approach',
                'summary': 'Academic paper exploring practical applications of quantum computing in cryptography, optimization, and machine learning.',
                'source': 'Nature',
                'link': 'https://www.nature.com/articles/s41586-019-0980-2',
                'resource_type': 'paper'
            },
            {
                'title': 'Database Design Principles',
                'summary': 'Essential guide to database design covering normalization, indexing, query optimization, and best practices for relational databases.',
                'source': 'W3Schools',
                'link': 'https://www.w3schools.com/sql/',
                'resource_type': 'article'
            }
        ]

        for resource_data in sample_resources:
            resource, created = AcademicResource.objects.get_or_create(
                title=resource_data['title'],
                defaults=resource_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created resource: {resource.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Resource already exists: {resource.title}')
                )

        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with sample resources!')
        )
