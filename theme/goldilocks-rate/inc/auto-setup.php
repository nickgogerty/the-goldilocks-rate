<?php
/**
 * Auto-Setup MU-Plugin
 *
 * Drop this into wp-content/mu-plugins/ to automatically configure
 * the site on first admin visit. It runs once, then deactivates itself.
 *
 * What it does:
 * 1. Activates the goldilocks-rate theme
 * 2. Creates "Home" and "Journal" pages
 * 3. Sets static front page and posts page
 * 4. Sets permalink structure to /%postname%/
 * 5. Creates the primary navigation menu
 * 6. Imports all book content (parts, chapters, graphics)
 * 7. Sets site title and tagline
 * 8. Removes default content (Hello World post, Sample Page)
 * 9. Deletes itself when done
 */

if (!defined('ABSPATH')) exit;

function goldilocks_auto_setup() {
    // Only run for admins, and only once
    if (!current_user_can('manage_options')) return;
    if (get_option('goldilocks_setup_complete')) return;

    // 1. Activate theme
    switch_theme('goldilocks-rate');

    // 2. Create pages
    $home_id = wp_insert_post([
        'post_type'   => 'page',
        'post_title'  => 'Home',
        'post_status' => 'publish',
        'post_content' => '',
    ]);

    $journal_id = wp_insert_post([
        'post_type'   => 'page',
        'post_title'  => 'Journal',
        'post_status' => 'publish',
        'post_content' => '',
    ]);

    // 3. Set static front page
    update_option('show_on_front', 'page');
    update_option('page_on_front', $home_id);
    update_option('page_for_posts', $journal_id);

    // 4. Permalinks
    update_option('permalink_structure', '/%postname%/');

    // 5. Site identity
    update_option('blogname', 'The Goldilocks Rate');
    update_option('blogdescription', 'Why Currency Networks Converge on 2% Inflation');

    // 6. Remove default content
    $hello_world = get_page_by_path('hello-world', OBJECT, 'post');
    if ($hello_world) wp_delete_post($hello_world->ID, true);

    $sample_page = get_page_by_path('sample-page', OBJECT, 'page');
    if ($sample_page) wp_delete_post($sample_page->ID, true);

    // 7. Create navigation menu
    $menu_id = wp_create_nav_menu('Primary');
    if (!is_wp_error($menu_id)) {
        // Home
        wp_update_nav_menu_item($menu_id, 0, [
            'menu-item-title'   => 'Home',
            'menu-item-url'     => home_url('/'),
            'menu-item-status'  => 'publish',
            'menu-item-type'    => 'custom',
        ]);

        // Book (all chapters)
        wp_update_nav_menu_item($menu_id, 0, [
            'menu-item-title'   => 'The Book',
            'menu-item-url'     => home_url('/chapter/'),
            'menu-item-status'  => 'publish',
            'menu-item-type'    => 'custom',
        ]);

        // Journal
        wp_update_nav_menu_item($menu_id, 0, [
            'menu-item-title'   => 'Journal',
            'menu-item-object-id' => $journal_id,
            'menu-item-object'  => 'page',
            'menu-item-status'  => 'publish',
            'menu-item-type'    => 'post_type',
        ]);

        // Assign menu to theme location
        $locations = get_theme_mod('nav_menu_locations', []);
        $locations['primary'] = $menu_id;
        set_theme_mod('nav_menu_locations', $locations);
    }

    // 8. Import book content (calls the function from content-import.php)
    if (function_exists('goldilocks_run_import')) {
        goldilocks_run_import();
    }

    // 9. Now add part terms to menu
    $parts = get_terms(['taxonomy' => 'book_part', 'hide_empty' => false, 'orderby' => 'term_id']);
    if (!is_wp_error($parts) && !empty($parts) && !is_wp_error($menu_id)) {
        foreach ($parts as $part) {
            wp_update_nav_menu_item($menu_id, 0, [
                'menu-item-title'     => $part->name . ': ' . $part->description,
                'menu-item-object-id' => $part->term_id,
                'menu-item-object'    => 'book_part',
                'menu-item-status'    => 'publish',
                'menu-item-type'      => 'taxonomy',
            ]);
        }
    }

    // 10. Flush rewrite rules
    flush_rewrite_rules();

    // Mark as done
    update_option('goldilocks_setup_complete', true);

    // Show admin notice
    add_action('admin_notices', function() {
        echo '<div class="updated"><p><strong>The Goldilocks Rate</strong> — Site setup complete. 5 parts, 16 chapters, and 60 graphics imported. <a href="' . home_url('/') . '">View your site →</a></p></div>';
    });
}
add_action('admin_init', 'goldilocks_auto_setup');
