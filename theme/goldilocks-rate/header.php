<!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="<?php bloginfo('description'); ?>">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>

<div class="site-container">
  <header class="site-header" role="banner">
    <div class="container">
      <div style="display:flex;align-items:baseline;gap:0;">
        <div class="site-title">
          <a href="<?php echo esc_url(home_url('/')); ?>">The Goldilocks Rate</a>
        </div>
        <span class="site-subtitle">Network Economics</span>
      </div>

      <button class="menu-toggle" aria-label="Toggle navigation" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>

      <nav class="main-nav" role="navigation" aria-label="Primary">
        <?php
        wp_nav_menu([
          'theme_location' => 'primary',
          'container'      => false,
          'fallback_cb'    => 'goldilocks_fallback_menu',
        ]);
        ?>
      </nav>
    </div>
  </header>

  <main class="content-area" role="main">
<?php

function goldilocks_fallback_menu() {
    echo '<ul>';
    echo '<li><a href="' . esc_url(home_url('/')) . '">Home</a></li>';

    $parts = goldilocks_get_parts();
    if (!empty($parts) && !is_wp_error($parts)) {
        foreach ($parts as $part) {
            echo '<li><a href="' . esc_url(get_term_link($part)) . '">' . esc_html($part->name) . '</a></li>';
        }
    }

    $blog_page = get_option('page_for_posts');
    if ($blog_page) {
        echo '<li><a href="' . esc_url(get_permalink($blog_page)) . '">Journal</a></li>';
    } else {
        echo '<li><a href="' . esc_url(home_url('/journal/')) . '">Journal</a></li>';
    }

    echo '</ul>';
}
