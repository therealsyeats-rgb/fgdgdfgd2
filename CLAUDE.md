# CLAUDE.md - AI Assistant Guide

## Project Overview

**Project Name**: Grand Leisure by Poolsuite - The Ralph Lauren Expansion Pack
**Type**: Static Single-Page Application (SPA)
**Website**: https://grandleisure.org
**Description**: A promotional website blending Ralph Lauren's timeless elegance with Poolsuite's sunny irreverence. This is an archived version from the Internet Archive's Wayback Machine.

## Technology Stack

### Core Technologies
- **Frontend Framework**: Vue.js (SPA)
- **CSS Framework**: Tailwind CSS v3.2.7
- **Build Output**: Pre-compiled/bundled static assets
- **Version Control**: Git

### Key Dependencies (Bundled)
- Vue.js runtime (in chunk-vendors.6096bae1.js)
- Tailwind CSS utilities (in app.daf868c9.css)
- Internet Archive playback scripts (wombat.js, bundle-playback.js)

### Custom Assets
- **Fonts**:
  - BentonSans (Condensed Medium)
  - BertholdScript (Regular)
  - PP Editorial New (Medium, Ultralight)
  - Pump W01 (Light)
  - Suisse International (Book)
  - Iconochive (Icon font)
- **Images**: Favicons, OG images, noise texture, loading animations

## Repository Structure

```
/
├── index.html                 # Main entry point - Vue app mounts to #app
├── css/
│   ├── app.daf868c9.css      # Tailwind CSS + custom styles (compiled)
│   ├── banner-styles.css     # Wayback Machine toolbar styles
│   └── iconochive.css        # Icon font styles
├── fonts/                     # Custom web fonts (WOFF/WOFF2)
│   ├── BentonSansCond-Medium.*
│   ├── BertholdScript-Regular.*
│   ├── PPEditorialNew-*.*
│   ├── PumpW01-Light.*
│   ├── SuisseIntl-Book.*
│   └── Iconochive-Regular.*
├── images/                    # Static images
│   ├── favicon-*.png         # Site favicons
│   ├── og.jpg                # Open Graph social sharing image
│   ├── noise.7f2f5230.png    # Grain texture overlay
│   └── wayback-toolbar-logo-*.png
└── js/                        # JavaScript bundles
    ├── app.32553831.js       # Main Vue application code
    ├── chunk-vendors.6096bae1.js  # Vue and vendor libraries
    ├── athena.js             # Archive.org analytics
    ├── bundle-playback.js    # Wayback playback functionality
    ├── ruffle.js             # Flash emulator
    ├── script.js             # Plausible analytics + Wayback
    └── wombat.js             # Wayback Machine rewriting engine
```

## Architecture & Design Patterns

### Application Type
This is a **pre-built, production-ready static website** with no build system in the repository. All assets are already compiled and bundled.

### Frontend Architecture
- **Single-Page Application** using Vue.js
- Mounted on `<div id="app"></div>` in index.html
- Lazy-loaded vendor chunks for performance
- Deferred script loading with `defer` attribute

### Styling Approach
- **Tailwind CSS** utility-first framework
- Custom color palette:
  - Main: `#2C395B` (dark blue)
  - Cream: `#EBE6DB` (beige/cream background)
  - Green: `#146B12`
  - Red: `#A84646`
- Custom font families defined via `@font-face`
- Grain texture background via `bg-grain` utility class
- Responsive breakpoints: `sm:`, `md:`, `lg:`, `xl:`, `2xl:`, `3xl:`

### Special Features
1. **Wayback Machine Integration**: Site is archived and includes playback scripts
2. **Analytics**: Plausible Analytics configured (privacy-focused)
3. **Custom Typography**: Multiple premium font families for branded experience
4. **Noise Texture**: Grain overlay for aesthetic effect
5. **Responsive Design**: Mobile-first with comprehensive breakpoint coverage

## Development Workflow

### Making Changes

#### HTML Changes
- Edit `index.html` directly
- Main structure is minimal - Vue app controls the DOM
- Meta tags are in `<head>` for SEO/social sharing

#### CSS Changes
- **Primary CSS**: `css/app.daf868c9.css` is the compiled Tailwind output
- **Note**: This is a production build - no source Tailwind config exists
- To make CSS changes:
  1. Edit the compiled CSS file directly (not ideal for large changes)
  2. OR consider adding a new CSS file and linking it in index.html
  3. For major redesigns, you would need to set up a build system

#### JavaScript Changes
- **Main App**: `js/app.32553831.js` contains the Vue application
- **Vendors**: `js/chunk-vendors.6096bae1.js` contains libraries
- **Note**: These are minified/bundled - difficult to modify directly
- For changes, you would need access to the source Vue files (not in repo)

#### Asset Changes
- **Fonts**: Add new font files to `/fonts/` and update CSS with `@font-face`
- **Images**: Place in `/images/` and reference in HTML/CSS/JS
- **Icons**: Iconochive font can be extended in `css/iconochive.css`

### Git Workflow
```bash
# Current branch
claude/claude-md-mizu3pl658t3ly6a-01SDN96ycDRF2FnYx2KCHVRg

# Check status
git status

# Stage changes
git add <files>

# Commit with descriptive message
git commit -m "Brief description of changes"

# Push to remote (with retry logic for network issues)
git push -u origin claude/claude-md-mizu3pl658t3ly6a-01SDN96ycDRF2FnYx2KCHVRg
```

### Deployment
This is a **static site** - deployment is straightforward:
1. Upload all files to any static hosting (Netlify, Vercel, GitHub Pages, S3, etc.)
2. Ensure all file paths are maintained
3. Set up proper MIME types for fonts (.woff, .woff2)
4. Configure HTTPS and proper headers for security

## Key Conventions & Best Practices

### File Naming
- Hashed filenames indicate cache-busted assets (e.g., `app.daf868c9.css`)
- If updating compiled assets, maintain hash pattern or update references

### Code Style
- **HTML**: Semantic, minimal structure
- **CSS**: Tailwind utility classes extensively used
- **Responsive Design**: Mobile-first approach

### Browser Support
Based on Tailwind v3.2.7 and modern CSS:
- Modern evergreen browsers (Chrome, Firefox, Safari, Edge)
- CSS Grid and Flexbox support required
- Custom properties (CSS variables) used

### Performance Considerations
- Deferred JavaScript loading
- Font display swap for FOUT prevention
- Compressed image formats
- Vendor chunk separation for caching

### SEO & Social Media
- Open Graph tags configured for Facebook/LinkedIn
- Twitter Card meta tags for Twitter sharing
- Proper title and description meta tags
- Favicon in multiple sizes including Apple touch icons

## Common Tasks for AI Assistants

### Reading the Codebase
1. Start with `index.html` to understand entry point
2. Examine `css/app.daf868c9.css` for styling patterns
3. Reference this CLAUDE.md for structure and conventions

### Making Content Changes
1. **Text/Meta**: Edit `index.html` directly
2. **Styling**: Modify `css/app.daf868c9.css` or add new CSS file
3. **Images**: Replace files in `/images/` maintaining filenames

### Adding Features
**Warning**: This is a production build without source files. Major feature additions would require:
1. Obtaining source Vue components
2. Setting up a build system (Vite/Webpack + Tailwind)
3. Rebuilding the application

For minor additions, consider:
- Adding vanilla JavaScript to a new file in `/js/`
- Including additional CSS in a new stylesheet
- Extending HTML structure in index.html

### Debugging
- Check browser console for JavaScript errors
- Verify all asset paths are correct
- Ensure fonts are loading (check Network tab)
- Validate responsive behavior across breakpoints

### Testing
1. **Visual Testing**: Open index.html in browser
2. **Responsive Testing**: Check across device sizes
3. **Cross-Browser**: Test in Chrome, Firefox, Safari
4. **Performance**: Use Lighthouse for audits
5. **Accessibility**: Check with WAVE or axe DevTools

## Important Notes for AI Assistants

### What NOT to Do
- ❌ Don't try to run `npm install` - no package.json exists
- ❌ Don't look for source Vue files - they're not in this repo
- ❌ Don't try to rebuild/compile - assets are pre-compiled
- ❌ Don't modify Wayback Machine scripts (athena.js, wombat.js, etc.)
- ❌ Don't remove Internet Archive attribution comments

### What TO Do
- ✅ Treat this as a static website
- ✅ Edit HTML/CSS directly for simple changes
- ✅ Maintain file structure and naming conventions
- ✅ Test changes by opening index.html locally
- ✅ Commit changes with clear, descriptive messages
- ✅ Preserve Internet Archive integration elements
- ✅ Keep responsive design principles

### Project Context
- This appears to be an **archived snapshot** from the Wayback Machine
- Original site: https://grandleisure.org
- Archive date markers in files: December 2024
- All Wayback Machine functionality should be preserved

## Questions & Troubleshooting

### "Where's the build system?"
This repo contains only the built/compiled output. Source files are not included.

### "How do I run a dev server?"
Use any static file server:
```bash
# Python
python -m http.server 8000

# Node.js (if http-server is installed)
npx http-server

# VS Code Live Server extension
```

### "Can I use Tailwind classes?"
The Tailwind CSS file is already compiled. You can use any classes already in the file, but adding new custom classes would require recompiling (not possible without source).

### "How do I modify the Vue app?"
Without source Vue files, modifications to the JavaScript application logic are very difficult. The bundled/minified code is not meant to be edited directly.

## Related Documentation

- **Tailwind CSS**: https://tailwindcss.com/docs
- **Vue.js**: https://vuejs.org/guide/
- **Internet Archive Wayback**: https://archive.org/web/
- **Poolsuite**: https://poolsuite.net/

---

**Last Updated**: 2025-12-10
**Maintainer**: AI Assistant (Claude)
**Repository**: therealsyeats-rgb/fgdgdfgd2
