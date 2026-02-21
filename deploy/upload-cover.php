<?php
/**
 * Upload book cover as WordPress media asset
 *
 * Run in Local's Site Shell:
 *   wp eval-file ~/Desktop/Network\ economics\ goldilocks/upload-cover.php
 */

if (!defined('ABSPATH')) {
    echo "Run via WP-CLI: wp eval-file upload-cover.php\n";
    exit;
}

echo "=== Uploading Book Cover ===\n\n";

// Source: theme assets directory
$theme_dir = get_template_directory();
$source = $theme_dir . '/assets/img/book-cover.png';

if (!file_exists($source)) {
    echo "ERROR: Cover not found at: $source\n";
    echo "Make sure the v3 theme is deployed first.\n";
    exit;
}

// Check if already uploaded
$existing = get_posts([
    'post_type'      => 'attachment',
    'post_status'    => 'inherit',
    'posts_per_page' => 1,
    'meta_query'     => [[
        'key'   => '_wp_attached_file',
        'value' => 'book-cover',
        'compare' => 'LIKE',
    ]],
]);

if (!empty($existing)) {
    echo "Cover already in media library (ID: {$existing[0]->ID})\n";
    echo "URL: " . wp_get_attachment_url($existing[0]->ID) . "\n";
    echo "Done.\n";
    exit;
}

// Upload
require_once(ABSPATH . 'wp-admin/includes/file.php');
require_once(ABSPATH . 'wp-admin/includes/media.php');
require_once(ABSPATH . 'wp-admin/includes/image.php');

$upload_dir = wp_upload_dir();
$dest = $upload_dir['path'] . '/book-cover.png';

copy($source, $dest);

$attachment = [
    'post_mime_type' => 'image/png',
    'post_title'     => 'The Goldilocks Rate — Book Cover',
    'post_content'   => '',
    'post_status'    => 'inherit',
    'guid'           => $upload_dir['url'] . '/book-cover.png',
];

$attach_id = wp_insert_attachment($attachment, $dest);

if (is_wp_error($attach_id)) {
    echo "ERROR: " . $attach_id->get_error_message() . "\n";
    exit;
}

$attach_data = wp_generate_attachment_metadata($attach_id, $dest);
wp_update_attachment_metadata($attach_id, $attach_data);

echo "Cover uploaded to media library.\n";
echo "  ID:  $attach_id\n";
echo "  URL: " . wp_get_attachment_url($attach_id) . "\n";
echo "\nDone.\n";
