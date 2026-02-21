# Deploy The Goldilocks Rate to WordPress.com

**Target:** thegoldilocksrate.wordpress.com

---

## Option A: WXR Import (Easiest — Works on Free Plan)

1. Go to **https://wordpress.com/import/thegoldilocksrate.wordpress.com**
2. Select **WordPress**
3. Upload `goldilocks-rate-export.xml` from this folder
4. Map the author and click **Import**
5. Go to **Settings → Reading** → set homepage to "The Goldilocks Rate" page

This imports all 15 chapters as posts (organized by Part categories) and the homepage as a static page.

---

## Option B: API Deployment (Automated)

```bash
# Get an OAuth token from https://developer.wordpress.com/apps/
export WPCOM_TOKEN="your_token_here"
python3 deploy_to_wpcom.py
```

This pushes content, categories, cover image, and homepage via the WordPress.com REST API.

---

## After Import: Theme & Graphics

### Choose a Theme
Go to **https://wordpress.com/themes/thegoldilocksrate.wordpress.com** and pick an editorial theme. Recommended:
- **Flavor** or **flavor Developer** — clean serif editorial
- **Flavor Publisher** — publication-style layout
- **Flavor Developer** — minimal, text-forward

### Upload Graphics
The 60 interactive HTML graphics are in `graphics-for-upload.zip`. On WordPress.com free/personal, HTML files can't be embedded as iframes. Two options:

**Option 1 (Business plan):** Upload HTML files to Media Library → embed as iframes in posts.

**Option 2 (Free plan):** Host graphics on GitHub Pages:
1. Create a repo: `goldilocks-graphics`
2. Upload the `assets/graphics/` folder
3. Enable GitHub Pages in repo settings
4. Graphics will be at: `https://yourusername.github.io/goldilocks-graphics/01_atomic_transaction.html`
5. Embed in WordPress posts as iframe blocks

### Upload Book Cover
1. Go to **https://wordpress.com/media/thegoldilocksrate.wordpress.com**
2. Upload `assets/graphics/book-cover.png` (or the actual cover from the theme)
3. Add to the homepage via the block editor

---

## Files in This Package

| File | Purpose |
|------|---------|
| `goldilocks-rate-export.xml` | WXR import file (15 chapters + homepage) |
| `deploy_to_wpcom.py` | API deployment script |
| `graphics-for-upload.zip` | 60 interactive HTML graphics |
| `assets/graphics/book-cover.png` | Book cover image |
| `goldilocks-rate-theme-v3.zip` | Custom theme (requires Business plan) |
| `update-content-v2.php` | WP-CLI content script (for Local/self-hosted) |
| `upload-cover.php` | WP-CLI media upload script |
