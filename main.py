from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader, select_autoescape

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI()
app.mount('/static', StaticFiles(directory=BASE_DIR / 'static'), name='static')
environment = Environment(
    loader=FileSystemLoader(BASE_DIR / 'templates'),
    autoescape=select_autoescape(['html', 'xml']),
)

portfolio_data = {
    'name': 'Alex Morgan',
    'title': 'Creative developer & digital maker',
    'about': 'I turn complex ideas into clear, tactile digital experiences. My work sits somewhere between thoughtful design, sturdy engineering, and the small details people remember.',
    'skills': ['Creative direction', 'Product design', 'Frontend development', 'Design systems', 'Prototyping', 'Motion', 'Accessibility', 'Content strategy'],
    'projects': [
        {'title': 'Tidepool', 'description': 'A calmer way for ocean researchers to collect, share, and understand field data.', 'tech': ['Next.js', 'TypeScript', 'Mapbox'], 'github': 'https://github.com/', 'live': 'https://example.com/'},
        {'title': 'Common Ground', 'description': 'A new identity and digital home for a community-led architecture studio.', 'tech': ['Astro', 'CMS', 'WebGL'], 'github': 'https://github.com/', 'live': ''},
        {'title': 'Soft Signal', 'description': 'An interactive archive of independent radio, built for curious listening.', 'tech': ['React', 'Audio API', 'Node.js'], 'github': 'https://github.com/', 'live': 'https://example.com/'},
    ],
    'experience': [
        {'date': '2022—now', 'role': 'Independent creative developer', 'company': 'Self-directed / remote'},
        {'date': '2019—22', 'role': 'Senior digital designer', 'company': 'Northstar Studio'},
        {'date': '2016—19', 'role': 'Product designer', 'company': 'Field Office'},
    ],
    'links': [
        {'name': 'Instagram', 'url': 'https://instagram.com/'},
        {'name': 'LinkedIn', 'url': 'https://linkedin.com/'},
        {'name': 'GitHub', 'url': 'https://github.com/'},
    ],
}


@app.get('/', response_class=HTMLResponse)
async def portfolio(request: Request) -> HTMLResponse:
    template = environment.get_template('index.html')
    return HTMLResponse(template.render(request=request, data=portfolio_data))
