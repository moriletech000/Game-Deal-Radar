# Game Deal Radar

A Flask-based web application that aggregates and displays video game deals from the CheapShark API. Browse hundreds of game deals, filter by price and genre, and discover the best savings available.

## Features

- **Real-time Deal Aggregation**: Fetches up to 200 game deals from CheapShark API
- **Price Filtering**: Set minimum and maximum price ranges to find deals within your budget
- **Genre Classification**: Automatically categorizes games by genre (RPG, Shooter, Strategy, Indie, Other)
- **Best Deals Showcase**: Highlights the top 5 deals with the highest savings percentages
- **Responsive Design**: Modern, gaming-themed UI with custom styling and Font Awesome icons
- **Deal Metrics**: View sale prices, original prices, and percentage savings for each game

## Technology Stack

- **Backend**: Flask (Python web framework)
- **API Integration**: CheapShark API for game deal data
- **Web Scraping**: BeautifulSoup4 (included for potential future enhancements)
- **HTTP Requests**: Requests library
- **Frontend**: HTML5, CSS3, Jinja2 templating
- **Icons**: Font Awesome 6.5.0
- **Fonts**: Google Fonts (Orbitron, Poppins)

## Project Structure

```
Scrape game/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── templates/
│   └── dashboard.html      # Main dashboard template
├── static/
│   ├── style.css          # Custom styling
│   └── banner-pic.jpg     # Banner image
├── test_app.py            # Application endpoint test
└── test_fetch.py          # Deal fetching test
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository

2. Create a virtual environment (recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

1. Start the Flask development server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Use the filter controls to:
   - Set minimum and maximum price ranges
   - Select a specific genre or view all genres
   - Click "Apply Filters" to update the results

### Running Tests

Test the deal fetching functionality:
```bash
python test_fetch.py
```

Test the Flask application endpoints:
```bash
python test_app.py
```

## Configuration

### Environment Variables

- `PORT`: Server port (default: 5000)

### API Configuration

The application uses the following CheapShark API endpoints:
- Deals API: `https://www.cheapshark.com/api/1.0/deals`
- Games API: `https://www.cheapshark.com/api/1.0/games`

Default settings:
- Store ID: 1 (Steam)
- Target deals: 200
- Sort by: Deal Rating
- Page size: 60 (API maximum)

## How It Works

1. **Deal Fetching**: The `fetch_deals()` function queries the CheapShark API with pagination to retrieve up to 200 deals within the specified price range.

2. **Genre Enrichment**: The `enrich_with_genre()` function applies keyword-based classification to categorize games by genre.

3. **Filtering**: User-selected filters (price range, genre) are applied to narrow down the displayed deals.

4. **Best Deals**: The top 5 deals with the highest savings percentages are highlighted in a separate section.

5. **Rendering**: The Flask route renders the dashboard template with filtered deals, best deals, and available genres.

## Limitations

- Genre classification is keyword-based and may not be 100% accurate (CheapShark API does not provide genre data)
- Deal availability depends on CheapShark API uptime and data freshness
- Maximum of 200 deals can be fetched per request due to pagination limits

## Future Enhancements

- Add user accounts and wishlist functionality
- Implement deal alerts and notifications
- Expand genre classification with machine learning
- Add more store filters beyond Steam
- Include game reviews and ratings
- Add historical price tracking

## API Attribution

This application uses the [CheapShark API](https://www.cheapshark.com/) to fetch game deal data. CheapShark is a price comparison website for digital PC games.

## License

This project is provided as-is for educational and personal use.

## Contributing

Contributions, issues, and feature requests are welcome. Feel free to check the issues page if you want to contribute.
