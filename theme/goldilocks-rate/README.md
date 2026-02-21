# The Goldilocks Rate — WordPress Theme

Custom WordPress theme for *The Goldilocks Rate: Why Currency Networks Converge on 2% Inflation*.

## Installation (Local by Flywheel)

### 1. Create the WordPress site
- Open Local → Create a new site → Name it `thegoldilocksrate`
- Choose PHP 8.1+, MySQL 8, Apache or Nginx

### 2. Install the theme
- Copy the entire `goldilocks-rate` folder into:
  ```
  ~/Local Sites/thegoldilocksrate/app/public/wp-content/themes/
  ```
- Go to **Appearance → Themes** → Activate **The Goldilocks Rate**

### 3. Import book content
- Go to **Appearance → Import Book Content**
- Click **Import Book Content** button
- This creates all 5 parts, 16 chapters, and links the 60 graphics

### 4. Set up navigation
- Go to **Appearance → Menus**
- Create a menu called "Primary"
- Add items: Home, Part I–V (from Book Parts), Journal
- Assign to **Primary Navigation** location

### 5. Configure pages
- Go to **Settings → Reading**
- Set "Your homepage displays" to **A static page**
- Homepage: create a page called "Home" (the front-page.php template handles it)
- Posts page: create a page called "Journal"

### 6. Set up permalinks
- Go to **Settings → Permalinks**
- Choose **Post name** (`/%postname%/`)
- Save (this flushes rewrite rules for custom post types)

### 7. Newsletter (optional)
- Go to **Appearance → Theme Settings**
- Enter your newsletter service action URL (Buttondown, Mailchimp, etc.)
- Update the `assets/js/main.js` newsletter form handler with your API endpoint

## Theme Structure

```
goldilocks-rate/
├── style.css              # Design system + all styles
├── functions.php          # CPTs, taxonomies, shortcodes, widgets
├── header.php             # Site header + navigation
├── footer.php             # Site footer
├── front-page.php         # Homepage (abstract + parts grid)
├── single-chapter.php     # Individual chapter view
├── taxonomy-book_part.php # Part overview (lists chapters)
├── archive-chapter.php    # All chapters view
├── index.php              # Blog/journal listing
├── single.php             # Single blog post
├── page.php               # Default page
├── search.php             # Search results
├── searchform.php         # Search form
├── 404.php                # 404 page
├── screenshot.png         # Theme preview
├── inc/
│   └── content-import.php # One-click book content importer
└── assets/
    ├── css/               # (reserved for additional styles)
    ├── js/
    │   └── main.js        # Mobile menu, iframe resize, newsletter
    ├── img/               # (reserved for images)
    └── graphics/          # 60 interactive HTML graphics (01–60)
```

## Using Graphics

Graphics are embedded via shortcode in the post editor:

```
[graphic file="01_atomic_transaction.html" caption="The Atomic Transaction" height="520"]
```

Or automatically rendered from the chapter's graphics meta field.

## Design System

- **Palette**: `#1a1a2e` (ink), `#E3120B` (accent red), `#f7f7f5` (background)
- **Type**: Source Serif 4 (headings/body), IBM Plex Sans (UI/data)
- **Style**: Economist-meets-Tufte. Clean, data-dense, no decoration.
