# Smart Academic Resource Finder

A single Django application that helps university students search for and bookmark academic resources from multiple sources including Google, YouTube, arXiv, and Semantic Scholar.

## Features

- 🔍 Search academic resources from multiple APIs
- 📚 Filter by resource type (Articles, Videos, Papers)
- 🔖 Bookmark favorite resources (requires login)
- 👤 User authentication (register/login)
- 📱 Responsive design with Tailwind CSS
- 🎨 Modern, accessible UI
- 🚀 Real-time search across multiple academic databases

## API Integrations

- **Google Custom Search API** - For academic articles and web resources
- **YouTube Data API** - For educational videos and lectures
- **arXiv API** - For research papers and preprints (no key required)
- **Semantic Scholar API** - For academic papers and citations
- **Hugging Face API** - For text summarization (optional)

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- API keys for external services (see API Setup section)

### Installation

1. **Download and extract** the project files to your desired directory

2. **Create a virtual environment** (recommended):
   \`\`\`bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   \`\`\`

3. **Install dependencies**:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. **Set up environment variables**:
   \`\`\`bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env file with your API keys
   \`\`\`

5. **Run database migrations**:
   \`\`\`bash
   python manage.py makemigrations
   python manage.py migrate
   \`\`\`

6. **Create a superuser** (optional, for admin access):
   \`\`\`bash
   python manage.py createsuperuser
   \`\`\`

7. **Populate with sample data**:
   \`\`\`bash
   python manage.py populate_data
   \`\`\`

8. **Start the development server**:
   \`\`\`bash
   python manage.py runserver
   \`\`\`

9. **Open your browser** and go to: `http://127.0.0.1:8000`

## Project Structure

This is a **single Django application** with everything consolidated in one place:

\`\`\`
smart-academic-finder/
├── manage.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── smart_academic_finder/
│   ├── __init__.py
│   ├── settings.py          # All configuration
│   ├── urls.py             # All URL routing
│   ├── wsgi.py
│   ├── models.py           # Database models
│   ├── views.py            # All view logic
│   ├── services.py         # API integrations
│   ├── admin.py            # Admin configuration
│   ├── apps.py
│   └── management/
│       └── commands/
│           └── populate_data.py
└── templates/
    ├── base.html
    ├── home.html
    ├── bookmarks.html
    └── registration/
        ├── login.html
        └── register.html
\`\`\`

## API Setup

### Required APIs

1. **Google Custom Search API**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Enable Custom Search API
   - Create credentials and get your API key
   - Set up a Custom Search Engine at [cse.google.com](https://cse.google.com/)
   - Get your Search Engine ID
   - Free tier: 100 searches/day

2. **YouTube Data API**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Enable YouTube Data API v3
   - Create credentials and get your API key
   - Free tier: 10,000 units/day

### Optional APIs

3. **Semantic Scholar API**:
   - Visit [Semantic Scholar API](https://www.semanticscholar.org/product/api)
   - Register for an API key (optional, has free tier without key)
   - Free tier: 100 requests/5 minutes

4. **Hugging Face API**:
   - Sign up at [Hugging Face](https://huggingface.co/)
   - Get your API token from settings
   - Free tier: 30,000 tokens/month

### Environment Variables

Add these to your `.env` file:

\`\`\`env
GOOGLE_API_KEY=replace with ur api key
GOOGLE_SEARCH_ENGINE_ID=your_search_engine_id
YOUTUBE_API_KEY=replace with ur api key
SEMANTIC_SCHOLAR_API_KEY=replace with ur api key  # optional
HF_API_KEY=replace with ur api key  # optional
\`\`\`

## Usage

### For Students:
- Search for academic topics using the main search bar
- Filter results by type (Articles, Videos, Papers)
- Create an account to bookmark resources
- Access bookmarked resources anytime
- Get results from multiple academic sources simultaneously

### For Administrators:
- Access admin panel at `/admin/`
- Add, edit, or remove local academic resources
- Manage user accounts and bookmarks
- Monitor API usage and errors

## Technology Stack

- **Backend**: Django 4.2+ (Single Application)
- **Frontend**: Django Templates + Tailwind CSS
- **Database**: SQLite (default, easily changeable)
- **Authentication**: Django's built-in auth system
- **APIs**: Multiple academic and search APIs

## Customization

### Adding More Resources

1. Use the admin panel (`/admin/`) to add resources manually
2. Or modify the `populate_data.py` command to add more sample data

### Styling

The project uses Tailwind CSS via CDN. To customize styles:
- Edit the HTML templates in the `templates/` directory
- Modify Tailwind classes directly in the HTML

### Database

By default, the project uses SQLite. To use PostgreSQL or MySQL:
1. Install the appropriate database adapter
2. Update the `DATABASES` setting in `settings.py`

## API Rate Limits

- **Google Custom Search**: 100 searches/day (free)
- **YouTube Data API**: 10,000 units/day (free)
- **arXiv API**: No rate limit (free)
- **Semantic Scholar**: 100 requests/5 minutes (free)
- **Hugging Face**: 30,000 tokens/month (free)

## Troubleshooting

### Common Issues

1. **API Key Errors**: Make sure all required API keys are set in your `.env` file
2. **Rate Limit Exceeded**: Check your API usage in respective consoles
3. **No Results**: Verify your API keys are valid and services are enabled
4. **Search Errors**: Check your internet connection and API service status

### Logs

Check Django logs for detailed error messages:
\`\`\`bash
python manage.py runserver --verbosity=2
\`\`\`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly with different API scenarios
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues:
1. Check that all dependencies are installed correctly
2. Ensure you've run the database migrations
3. Verify Python version compatibility
4. Check the Django documentation for troubleshooting

## Next Steps

Consider adding these features:
- Advanced search with filters
- Resource ratings and reviews
- Categories and tags
- Export bookmarks functionality
- Email notifications
- API endpoints for mobile apps
