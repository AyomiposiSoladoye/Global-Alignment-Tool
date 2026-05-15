# Phase D - Web-Based Global Sequence Alignment Tool

## Overview
Phase D provides a complete web-based interface for global sequence alignment using Flask, HTML5, CSS3, and JavaScript.

## Files
- `app.py` - Flask server with 6 REST API endpoints
- `templates/index.html` - Responsive web interface (4 tabs)
- `static/style.css` - Complete responsive styling (1000+ lines)
- `static/script.js` - Client-side interactivity (AJAX, modal dialogs)
- `uploads/` - Directory for file uploads

## Installation

```bash
pip install Flask==3.0.0 Werkzeug==3.0.0
```

## Running the Web Server

```bash
python phase_d/app.py
```

Then open your browser to: **http://127.0.0.1:5000**

## Features

### Tab 1: Align Sequences
- Username input (for database tracking)
- Sequence type dropdown (DNA, RNA, Protein)
- Scoring preset dropdown (6 presets)
- Two sequence input fields
- **Perform Alignment** button
- Complete score matrix display
- Aligned sequences with visual alignment string
- Final alignment score
- **Clear** button to reset form

### Tab 2: My Records
- Enter username to view personal alignment history
- Displays all alignments for that user
- Shows: ID, sequence type, alignment score, preset used, timestamp
- Delete individual records

### Tab 3: All Records
- View all alignments in database
- Shows: Total records, total users
- Lists recent alignments with user info
- Delete records with confirmation

### Tab 4: About
- Tool description
- Features overview
- Scoring presets reference
- Alignment notation guide

## API Endpoints

### POST /api/align
Perform a sequence alignment
```json
Request:
{
  "username": "john_doe",
  "seq1": "ATGC",
  "seq2": "ATCC",
  "seq_type": "DNA",
  "preset": "DNA_STANDARD"
}

Response:
{
  "success": true,
  "aligned_seq1": "ATGC",
  "aligned_seq2": "ATCC",
  "alignment_string": "||:|",
  "score": 5,
  "matrix": [[0, -2, ...], ...],
  "seq_type": "DNA",
  "preset_name": "DNA Standard"
}
```

### GET /api/records/<username>
Get user's alignment records
```json
Response:
{
  "success": true,
  "records": [
    {
      "id": 1,
      "username": "john_doe",
      "seq_type": "DNA",
      "score": 5,
      "preset": "DNA_STANDARD",
      "timestamp": "2024-12-15 10:30:45"
    }
  ]
}
```

### GET /api/all-records
Get all alignment records
```json
Response:
{
  "success": true,
  "records": [...],
  "total_records": 42,
  "total_users": 15
}
```

### GET /api/stats
Get database statistics
```json
Response:
{
  "success": true,
  "total_records": 42,
  "total_users": 15
}
```

### DELETE /api/delete-record/<id>
Delete an alignment record

## Web Interface Design

### Layout
- **Responsive**: Desktop (2-column) → Tablet (1-column) → Mobile (full-width)
- **Color Scheme**: Blue primary (#1E90FF), Dark blue (#0047AB), Light blue background (#E6F2FF)
- **Tabs**: Horizontal navigation with active tab highlighting
- **Form**: Clean input layout with labels and placeholders
- **Results**: Monospace font for code/alignment display

### Styling Features
- Gradient header
- Smooth tab transitions
- Loading spinner during processing
- Modal dialogs for feedback
- Button hover effects
- Responsive grid layout

### JavaScript Features
- Tab switching with smooth fade-in
- Form validation
- AJAX requests with error handling
- Loading state management
- Modal dialog for long operations
- Delete confirmation dialogs
- Real-time result display

## Database Integration

The Phase D web app uses the same SQLite database as Phase B:
- Automatically initializes on first run
- Stores all alignments with user metadata
- Supports record viewing and deletion
- Provides statistics (total records, total users)

## Browser Compatibility
- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (responsive design)

## Configuration
- **Debug**: True (set to False for production)
- **Host**: 127.0.0.1 (localhost only)
- **Port**: 5000
- **Max Upload Size**: 16MB

## Performance Notes
- Score matrix limited to first 10x10 for display (full matrix stored in DB)
- Records paginated to show first 50-100 entries
- AJAX calls reduce page reloads
- Client-side form validation before server submission

## Security Considerations
- Input validation on both client and server
- Username validation (no injection possible)
- SQL prepared statements prevent injection
- CORS handled implicitly (same-origin)
- No authentication in Phase D (educational tool)

## Deployment to Free Hosting (Phase E)

To deploy to free hosting:
1. Render.com - Recommended
2. PythonAnywhere
3. Railway
4. Fly.io
5. Heroku (free tier ended, but alternatives available)

See main README.md for Phase E deployment details.

## Testing

All features can be tested through the web interface:
1. Enter username
2. Select sequence type (DNA/RNA/Protein)
3. Select scoring preset
4. Paste sequences
5. Click Align
6. View results
7. Check My Records
8. Check All Records

## Troubleshooting

**Port 5000 already in use:**
```bash
# Change port in app.py line 40 or
python phase_d/app.py 5001  # Run on different port
```

**Database locked error:**
- Close other instances of the app
- Delete alignments.db and restart

**Blank results page:**
- Check browser console for JavaScript errors
- Verify server is running
- Check input validation messages

## Next Steps
- Phase E: Deploy to free hosting platform with full database persistence
