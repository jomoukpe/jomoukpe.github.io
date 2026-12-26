# Josias Moukpe - Personal Website

Personal website and portfolio for Josias Moukpe, AI researcher and founder.

**Live site** [jomoukpe.me](https://jomoukpe.me/)

## Overview

This is a modern, responsive academic personal website built with vanilla HTML, CSS, and JavaScript. The site showcases research interests, publications, projects, professional experience, and provides an interactive timeline of career milestones.

## Features

### Core Features
- **Responsive Design** - Fully optimized for desktop, tablet, and mobile devices
- **Light/Dark Mode Toggle** - User-selectable theme with persistent preference storage
- **Smooth Animations** - Subtle transitions and hover effects throughout
- **Accessibility** - Semantic HTML, ARIA labels, and keyboard navigation support

### Interactive Elements
- **Vertical Scroll Navigation** - Fixed sidebar with progress bar, section markers, and quick navigation buttons
- **Horizontal Timeline** - Scrollable career timeline with date markers and hover effects
- **Collapsible Research Interests** - Expandable descriptions for each research area
- **Literature Database** - Curated collection of research paper summaries across multiple domains

### Content Sections
1. **Bio** - Professional summary with links to affiliations (NASA, NVIDIA Inception, Algorithmic Research Group)
2. **Research Interests** - World models, humanoid robotics and recursive self-improvement
3. **Open to Opportunities** - Call-to-action for collaboration and employment
4. **Recent Updates** - Interactive timeline of career milestones
5. **Selected Works** - Publications, products, and projects with color-coded categories
6. **Miscellanea** - Awards, technical highlights, talks, and resources
7. **Origins** - Interactive map showing Lomé, Togo

## Technology Stack

- **HTML5** - Semantic markup
- **CSS3** - Custom properties, flexbox, grid, animations
- **JavaScript (ES6+)** - Vanilla JS for all interactions
- **Fonts:**
  - [Space Mono](https://fonts.google.com/specimen/Space+Mono) - Primary monospace font
  - [Fira Code](https://fonts.google.com/specimen/Fira+Code) - Code and UI elements
  - [Source Sans 3](https://fonts.google.com/specimen/Source+Sans+3) - Body text
- **Icons:**
  - [Font Awesome](https://fontawesome.com/) - General icons
  - [Academicons](https://jpswalsh.github.io/academicons/) - Academic/research icons

## Project Structure

```
jomoukpe.github.io/
├── index.html              # Main landing page
├── css/
│   ├── academic.css        # Main stylesheet
│   ├── base.css           # Legacy styles
│   ├── main.css           # Legacy styles
│   └── vendor.css         # Third-party styles
├── js/
│   ├── academic.js        # Main interactive features
│   └── main.js            # Legacy scripts
├── assets/
│   ├── favicon.jpeg       # Site favicon
│   ├── pp.jpeg           # Profile photo
│   └── resume_cv.pdf     # Downloadable resume
├── literature/
│   ├── index.html         # Literature hub
│   ├── representation/    # Representation learning papers
│   ├── pertinentml/       # Pertinent ML papers
│   ├── mypapers/          # Published works
│   ├── imbalanced_classification/
│   ├── imbalanced_regression/
│   └── sepforecasting/    # SEP forecasting papers
└── images/                # Project and research images

```

## Key Interactions

### Scroll Navigation
- Fixed vertical progress bar with clickable section markers
- Smooth scroll to section on marker click
- Auto-disable top/bottom buttons at scroll limits

### Timeline
- Native horizontal scrolling with custom navigation buttons
- Mouse wheel support (vertical scroll → horizontal movement)
- Touch/swipe friendly on mobile
- Hover effects on timeline items (scale text + tick)

### Theme Toggle
- Persistent preference saved to `localStorage`
- Smooth transitions between light and dark modes
- Respects system preference on first visit

## Color Scheme

### Light Mode
- Primary Accent: `#2563eb` (Blue)
- Hover: `#1d4ed8` (Darker Blue)
- Publications: `#4285f4` (Blue)
- Products: `#ea8c00` (Orange)
- Projects: `#34a853` (Green)

### Dark Mode
- Primary Accent: `#58a6ff` (Light Blue)
- Hover: `#79b8ff` (Lighter Blue)
- Background: `#0d1117`

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile Safari (iOS 14+)
- Chrome Mobile (Android 10+)

## Development

No build process required. Simply open `index.html` in a browser or use a local server:

```bash
# Python 3
python -m http.server 8000

# Node.js (http-server)
npx http-server

# VS Code Live Server extension
```

## Deployment

[GitHub Pages](.github/workflows/static.yml) publishes the static files on pushes to `master` or a manual workflow run.

## Profile and search

The homepage uses [ProfilePage and Person microdata](https://developers.google.com/search/docs/appearance/structured-data/profile-page) on the visible name, portrait, biography, publication bylines and profile links. Mark only verified personal profiles with `itemprop="sameAs"`. Keep publication names faithful to the cited papers.

The canonical URL is [https://jomoukpe.me/](https://jomoukpe.me/). Open Graph supplies the title, description and portrait for sharing. X uses the summary card. Update `sitemap.xml` when adding public portfolio pages. Use the directory URL for an index page.

Run `python3 tests/check_profile.py` from the root to check the static metadata and links without network access. After publication, [URL Inspection](https://support.google.com/webmasters/answer/9012289) can show the address Google chose. Search results and link previews may change independently.

## Credits

- Design inspired by academic personal websites and modern portfolio layouts
- Icons from Font Awesome and Academicons
- Fonts from Google Fonts
- Map integration via OpenStreetMap

## License

All rights reserved. Content and design © 2025 Josias Moukpe.

## Contact

- **Email:** josiasmoukpe@gmail.com
- **Google Scholar:** [Profile](https://scholar.google.com/citations?user=W1DOvzUAAAAJ)
- **GitHub:** [@ERUD1T3](https://github.com/ERUD1T3)
- **LinkedIn:** [Josias Moukpe](https://www.linkedin.com/in/jmoukpe/)
- **X/Twitter:** [@jomoukpe](https://x.com/jomoukpe)

---

**Last Updated:** December 2024
