<?php
/**
 * The Goldilocks Rate — Theme Functions
 *
 * @package GoldilocksRate
 */

define('GOLDILOCKS_VERSION', '1.0.0');

// Include content import tool
require_once get_template_directory() . '/inc/content-import.php';

// ============================================
// THEME SETUP
// ============================================

function goldilocks_setup() {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('html5', ['search-form', 'comment-form', 'comment-list', 'gallery', 'caption']);
    add_theme_support('editor-styles');

    register_nav_menus([
        'primary' => __('Primary Navigation', 'goldilocks-rate'),
        'footer'  => __('Footer Navigation', 'goldilocks-rate'),
    ]);
}
add_action('after_setup_theme', 'goldilocks_setup');

// ============================================
// ENQUEUE STYLES & SCRIPTS
// ============================================

function goldilocks_enqueue() {
    // Google Fonts
    wp_enqueue_style(
        'goldilocks-fonts',
        'https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,300;0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400&display=swap',
        [],
        null
    );

    // Main stylesheet
    wp_enqueue_style('goldilocks-style', get_stylesheet_uri(), ['goldilocks-fonts'], GOLDILOCKS_VERSION);

    // Theme JS
    wp_enqueue_script('goldilocks-script', get_template_directory_uri() . '/assets/js/main.js', [], GOLDILOCKS_VERSION, true);
}
add_action('wp_enqueue_scripts', 'goldilocks_enqueue');

// ============================================
// CUSTOM POST TYPE: CHAPTERS
// ============================================

function goldilocks_register_chapter_cpt() {
    $labels = [
        'name'               => 'Chapters',
        'singular_name'      => 'Chapter',
        'menu_name'          => 'Book Chapters',
        'add_new'            => 'Add Chapter',
        'add_new_item'       => 'Add New Chapter',
        'edit_item'          => 'Edit Chapter',
        'new_item'           => 'New Chapter',
        'view_item'          => 'View Chapter',
        'search_items'       => 'Search Chapters',
        'not_found'          => 'No chapters found',
    ];

    $args = [
        'labels'             => $labels,
        'public'             => true,
        'has_archive'        => true,
        'rewrite'            => ['slug' => 'chapter', 'with_front' => false],
        'supports'           => ['title', 'editor', 'excerpt', 'thumbnail', 'custom-fields', 'revisions'],
        'menu_icon'          => 'dashicons-book-alt',
        'menu_position'      => 5,
        'show_in_rest'       => true,
        'hierarchical'       => false,
    ];

    register_post_type('chapter', $args);
}
add_action('init', 'goldilocks_register_chapter_cpt');

// ============================================
// CUSTOM TAXONOMY: BOOK PARTS
// ============================================

function goldilocks_register_part_taxonomy() {
    $labels = [
        'name'              => 'Parts',
        'singular_name'     => 'Part',
        'menu_name'         => 'Book Parts',
        'add_new_item'      => 'Add New Part',
        'edit_item'         => 'Edit Part',
        'search_items'      => 'Search Parts',
    ];

    $args = [
        'labels'            => $labels,
        'hierarchical'      => true,
        'public'            => true,
        'rewrite'           => ['slug' => 'part', 'with_front' => false],
        'show_in_rest'      => true,
        'show_admin_column' => true,
    ];

    register_taxonomy('book_part', 'chapter', $args);
}
add_action('init', 'goldilocks_register_part_taxonomy');

// ============================================
// CHAPTER META BOXES
// ============================================

function goldilocks_add_chapter_meta_boxes() {
    add_meta_box(
        'chapter_details',
        'Chapter Details',
        'goldilocks_chapter_meta_callback',
        'chapter',
        'side',
        'high'
    );

    add_meta_box(
        'chapter_graphics',
        'Interactive Graphics',
        'goldilocks_graphics_meta_callback',
        'chapter',
        'normal',
        'high'
    );
}
add_action('add_meta_boxes', 'goldilocks_add_chapter_meta_boxes');

function goldilocks_chapter_meta_callback($post) {
    wp_nonce_field('goldilocks_chapter_meta', 'goldilocks_chapter_nonce');

    $chapter_number = get_post_meta($post->ID, '_chapter_number', true);
    $chapter_subtitle = get_post_meta($post->ID, '_chapter_subtitle', true);
    $chapter_order = get_post_meta($post->ID, '_chapter_order', true);

    echo '<p><label for="chapter_number"><strong>Chapter Number:</strong></label><br>';
    echo '<input type="text" id="chapter_number" name="chapter_number" value="' . esc_attr($chapter_number) . '" style="width:100%;" placeholder="e.g., 1"></p>';

    echo '<p><label for="chapter_subtitle"><strong>Subtitle:</strong></label><br>';
    echo '<input type="text" id="chapter_subtitle" name="chapter_subtitle" value="' . esc_attr($chapter_subtitle) . '" style="width:100%;" placeholder="Brief chapter description"></p>';

    echo '<p><label for="chapter_order"><strong>Sort Order:</strong></label><br>';
    echo '<input type="number" id="chapter_order" name="chapter_order" value="' . esc_attr($chapter_order) . '" style="width:100%;" placeholder="1"></p>';
}

function goldilocks_graphics_meta_callback($post) {
    $graphics = get_post_meta($post->ID, '_chapter_graphics', true);
    if (!$graphics) $graphics = '';

    echo '<p>Enter graphic filenames (one per line, e.g., <code>01_atomic_transaction.html</code>). Graphics should be in <code>/wp-content/themes/goldilocks-rate/assets/graphics/</code>.</p>';
    echo '<textarea id="chapter_graphics" name="chapter_graphics" rows="6" style="width:100%;font-family:monospace;font-size:13px;">' . esc_textarea($graphics) . '</textarea>';
    echo '<p class="description">Each graphic will be embedded as an interactive iframe within the chapter.</p>';
}

function goldilocks_save_chapter_meta($post_id) {
    if (!isset($_POST['goldilocks_chapter_nonce']) || !wp_verify_nonce($_POST['goldilocks_chapter_nonce'], 'goldilocks_chapter_meta')) return;
    if (defined('DOING_AUTOSAVE') && DOING_AUTOSAVE) return;
    if (!current_user_can('edit_post', $post_id)) return;

    $fields = ['chapter_number', 'chapter_subtitle', 'chapter_order', 'chapter_graphics'];
    foreach ($fields as $field) {
        if (isset($_POST[$field])) {
            update_post_meta($post_id, '_' . $field, sanitize_textarea_field($_POST[$field]));
        }
    }
}
add_action('save_post_chapter', 'goldilocks_save_chapter_meta');

// ============================================
// GRAPHIC EMBED SHORTCODE
// ============================================

function goldilocks_graphic_shortcode($atts) {
    $atts = shortcode_atts([
        'file'    => '',
        'height'  => '520',
        'caption' => '',
    ], $atts, 'graphic');

    if (empty($atts['file'])) return '';

    $file = sanitize_file_name($atts['file']);
    $url = get_template_directory_uri() . '/assets/graphics/' . $file;
    $height = intval($atts['height']);
    $caption = $atts['caption'] ?: goldilocks_filename_to_title($file);
    $id = 'graphic-' . sanitize_title($file);

    // Build embed code for sharing
    $embed_code = '<iframe src="' . esc_url($url) . '" width="100%" height="' . $height . '" frameborder="0" title="' . esc_attr($caption) . '"></iframe>';

    $output = '<figure class="graphic-embed" id="' . esc_attr($id) . '" data-file="' . esc_attr($file) . '">';
    $output .= '<iframe src="' . esc_url($url) . '" style="min-height:' . $height . 'px;" loading="lazy" title="' . esc_attr($caption) . '"></iframe>';
    $output .= '<figcaption class="graphic-embed__footer">';
    $output .= '<span class="graphic-embed__caption">' . esc_html($caption) . '</span>';
    $output .= '<div class="graphic-embed__toolbar">';
    $output .= '<button class="graphic-btn" data-action="png" data-target="' . esc_attr($id) . '" title="Save as PNG"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg> PNG</button>';
    $output .= '<button class="graphic-btn" data-action="embed" data-embed="' . esc_attr($embed_code) . '" title="Copy embed code"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg> Embed</button>';
    $output .= '<button class="graphic-btn" data-action="link" data-url="' . esc_url($url) . '" title="Copy link"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 007.54.54l3-3a5 5 0 00-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 00-7.54-.54l-3 3a5 5 0 007.07 7.07l1.71-1.71"/></svg> Link</button>';
    $output .= '<a class="graphic-btn" href="' . esc_url($url) . '" target="_blank" title="Open fullscreen"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg></a>';
    $output .= '</div>';
    $output .= '</figcaption>';
    $output .= '</figure>';

    return $output;
}
add_shortcode('graphic', 'goldilocks_graphic_shortcode');

// ============================================
// BREADCRUMB HELPER
// ============================================

function goldilocks_breadcrumbs() {
    $crumbs = '<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>';
    $crumbs .= '<li><a href="' . home_url('/') . '">Home</a></li>';

    if (is_singular('chapter')) {
        $parts = get_the_terms(get_the_ID(), 'book_part');
        if ($parts && !is_wp_error($parts)) {
            $part = $parts[0];
            $crumbs .= '<li><a href="' . get_term_link($part) . '">' . esc_html($part->name) . '</a></li>';
        }
        $crumbs .= '<li aria-current="page">Chapter ' . get_post_meta(get_the_ID(), '_chapter_number', true) . '</li>';
    } elseif (is_tax('book_part')) {
        $crumbs .= '<li><a href="' . home_url('/chapter/') . '">The Book</a></li>';
        $crumbs .= '<li aria-current="page">' . single_term_title('', false) . '</li>';
    } elseif (is_post_type_archive('chapter')) {
        $crumbs .= '<li aria-current="page">The Book</li>';
    } elseif (is_singular('post')) {
        $crumbs .= '<li><a href="' . get_permalink(get_option('page_for_posts')) . '">Journal</a></li>';
        $crumbs .= '<li aria-current="page">' . get_the_title() . '</li>';
    }

    $crumbs .= '</ol></nav>';
    return $crumbs;
}

// ============================================
// NARRATIVE TRANSITION DATA
// ============================================

function goldilocks_get_chapter_transition($chapter_number) {
    $transitions = [
        1  => ['next_hook' => 'We\'ve seen that economies are transaction networks. But what enables those transactions? The answer is older than civilisation itself.'],
        2  => ['next_hook' => 'Any good can become currency — but not every currency survives. What determines whether a token thrives or dies?'],
        3  => ['next_hook' => 'The three states explain what happens to tokens. But currency has a deeper structure — two separable traits that determine its fate.'],
        4  => ['next_hook' => 'Protocol and medium are separable. But how do we measure which media are better? Ten dimensions hold the answer.'],
        5  => ['next_hook' => 'Electronic media score highest on nine dimensions. But on the tenth — intrinsic value — they score zero. And that turns out to be exactly right.'],
        6  => ['next_hook' => 'Zero intrinsic value maximises flow. But network effects mean only a few protocols survive. Why do the winners win?'],
        7  => ['next_hook' => 'Winner-take-most dynamics concentrate power. When the losers fail, they fail catastrophically. Five cases show the pattern.'],
        8  => ['next_hook' => 'Hyperinflation kills protocols. But how long do currencies typically survive, and what predicts their lifespan?'],
        9  => ['next_hook' => 'Most currencies die young. When they do, populations face an impossible choice — one that reveals a deep paradox.'],
        10 => ['next_hook' => 'Dollarisation shows that networks converge on stability. But how did 60+ countries independently arrive at the same 2% target?'],
        11 => ['next_hook' => 'The target was an accident. But is there a mathematical reason it works? An agent-based model reveals the answer.'],
        12 => ['next_hook' => 'The flow curve peaks at π ≈ g. The asymmetry favours a small positive buffer. Cross-country data confirms the prediction.'],
        13 => ['next_hook' => 'The Goldilocks zone is defined. But what does this mean for the future — for Bitcoin, for stablecoins, for central banks?'],
        14 => ['next_hook' => 'Two thousand years of experiments converge on the same answer. But the answer depends on g — and g is about to change.'],
        15 => null,
    ];
    return isset($transitions[$chapter_number]) ? $transitions[$chapter_number] : null;
}

// ============================================
// NEWSLETTER WIDGET
// ============================================

class Goldilocks_Newsletter_Widget extends WP_Widget {
    public function __construct() {
        parent::__construct('goldilocks_newsletter', 'Newsletter Signup', [
            'description' => 'Email newsletter signup form'
        ]);
    }

    public function widget($args, $instance) {
        echo $args['before_widget'];
        goldilocks_newsletter_form();
        echo $args['after_widget'];
    }

    public function form($instance) {
        echo '<p>Displays the newsletter signup form. Configure your email service in Theme Settings.</p>';
    }
}

function goldilocks_register_widgets() {
    register_widget('Goldilocks_Newsletter_Widget');
}
add_action('widgets_init', 'goldilocks_register_widgets');

// ============================================
// NEWSLETTER FORM TEMPLATE FUNCTION
// ============================================

function goldilocks_newsletter_form() {
    ?>
    <div class="newsletter">
        <div class="newsletter__label">Stay informed</div>
        <div class="newsletter__title">Network Economics Research</div>
        <div class="newsletter__desc">New chapters, updated graphics, and ongoing research on currency networks and inflation targeting.</div>
        <form class="newsletter__form" action="#" method="post" id="newsletter-form">
            <input type="email" class="newsletter__input" name="email" placeholder="your@email.com" required aria-label="Email address">
            <button type="submit" class="newsletter__button">Subscribe</button>
        </form>
        <div id="newsletter-message" style="display:none; margin-top:12px; font-family:var(--font-sans); font-size:0.78rem;"></div>
    </div>
    <?php
}

// ============================================
// THEME OPTIONS PAGE
// ============================================

function goldilocks_add_options_page() {
    add_theme_page(
        'Goldilocks Rate Settings',
        'Theme Settings',
        'manage_options',
        'goldilocks-settings',
        'goldilocks_settings_page'
    );
}
add_action('admin_menu', 'goldilocks_add_options_page');

function goldilocks_register_settings() {
    register_setting('goldilocks_options', 'goldilocks_newsletter_action');
    register_setting('goldilocks_options', 'goldilocks_jel_codes');
    register_setting('goldilocks_options', 'goldilocks_author_name');
}
add_action('admin_init', 'goldilocks_register_settings');

function goldilocks_settings_page() {
    ?>
    <div class="wrap">
        <h1>The Goldilocks Rate — Theme Settings</h1>
        <form method="post" action="options.php">
            <?php settings_fields('goldilocks_options'); ?>
            <table class="form-table">
                <tr>
                    <th>Newsletter Form Action URL</th>
                    <td><input type="url" name="goldilocks_newsletter_action" value="<?php echo esc_attr(get_option('goldilocks_newsletter_action')); ?>" class="regular-text" placeholder="https://buttondown.email/api/..."></td>
                </tr>
                <tr>
                    <th>Author Name</th>
                    <td><input type="text" name="goldilocks_author_name" value="<?php echo esc_attr(get_option('goldilocks_author_name', 'Network Economics')); ?>" class="regular-text"></td>
                </tr>
                <tr>
                    <th>JEL Classification Codes</th>
                    <td><input type="text" name="goldilocks_jel_codes" value="<?php echo esc_attr(get_option('goldilocks_jel_codes', 'E31, E52, D85, G12')); ?>" class="regular-text"></td>
                </tr>
            </table>
            <?php submit_button(); ?>
        </form>
    </div>
    <?php
}

// ============================================
// HELPER FUNCTIONS
// ============================================

/**
 * Get chapters for a given part, ordered by chapter_order meta.
 */
function goldilocks_get_chapters_by_part($part_slug) {
    return new WP_Query([
        'post_type'      => 'chapter',
        'posts_per_page' => -1,
        'tax_query'      => [
            [
                'taxonomy' => 'book_part',
                'field'    => 'slug',
                'terms'    => $part_slug,
            ],
        ],
        'meta_key'       => '_chapter_order',
        'orderby'        => 'meta_value_num',
        'order'          => 'ASC',
    ]);
}

/**
 * Get all parts ordered by term order.
 */
function goldilocks_get_parts() {
    return get_terms([
        'taxonomy'   => 'book_part',
        'hide_empty' => false,
        'orderby'    => 'term_id',
        'order'      => 'ASC',
    ]);
}

/**
 * Get adjacent chapter (prev or next).
 */
function goldilocks_get_adjacent_chapter($current_order, $direction = 'next') {
    $compare = ($direction === 'next') ? '>' : '<';
    $order = ($direction === 'next') ? 'ASC' : 'DESC';

    $query = new WP_Query([
        'post_type'      => 'chapter',
        'posts_per_page' => 1,
        'meta_key'       => '_chapter_order',
        'meta_value'     => $current_order,
        'meta_compare'   => $compare,
        'meta_type'      => 'NUMERIC',
        'orderby'        => 'meta_value_num',
        'order'          => $order,
    ]);

    return $query->have_posts() ? $query->posts[0] : null;
}

/**
 * Render chapter graphics from meta field.
 */
function goldilocks_render_chapter_graphics($post_id) {
    $graphics = get_post_meta($post_id, '_chapter_graphics', true);
    if (empty($graphics)) return;

    $files = array_filter(array_map('trim', explode("\n", $graphics)));
    foreach ($files as $file) {
        echo do_shortcode('[graphic file="' . esc_attr($file) . '" caption="' . esc_attr(goldilocks_filename_to_title($file)) . '"]');
    }
}

/**
 * Convert filename to readable title.
 * e.g., "01_atomic_transaction.html" → "The Atomic Transaction"
 */
function goldilocks_filename_to_title($filename) {
    $name = pathinfo($filename, PATHINFO_FILENAME);
    $name = preg_replace('/^\d+_/', '', $name); // Remove leading number
    $name = str_replace('_', ' ', $name);
    return ucwords($name);
}

// ============================================
// CONTENT WIDTH
// ============================================

function goldilocks_content_width() {
    $GLOBALS['content_width'] = 680;
}
add_action('after_setup_theme', 'goldilocks_content_width', 0);

// ============================================
// DISABLE EMOJI (performance)
// ============================================

remove_action('wp_head', 'print_emoji_detection_script', 7);
remove_action('wp_print_styles', 'print_emoji_styles');
