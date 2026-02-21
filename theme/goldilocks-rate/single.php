<?php
/**
 * Single Blog Post
 */
get_header();
?>

<div class="container">
  <?php while (have_posts()) : the_post(); ?>
  <article class="chapter" id="post-<?php the_ID(); ?>">
    <header class="chapter-header">
      <div class="chapter-header__number"><?php echo get_the_date('j F Y'); ?></div>
      <h1 class="chapter-header__title"><?php the_title(); ?></h1>
      <?php if (has_excerpt()) : ?>
        <p class="chapter-header__summary"><?php echo get_the_excerpt(); ?></p>
      <?php endif; ?>
    </header>

    <div class="chapter-content">
      <?php the_content(); ?>
    </div>

    <?php
    $prev = get_previous_post();
    $next = get_next_post();
    if ($prev || $next) :
    ?>
    <nav class="chapter-nav" aria-label="Post navigation">
      <?php if ($prev) : ?>
      <a class="chapter-nav__link" href="<?php echo get_permalink($prev); ?>">
        <div class="chapter-nav__label">&larr; Previous</div>
        <div class="chapter-nav__title"><?php echo esc_html($prev->post_title); ?></div>
      </a>
      <?php else : ?><span></span><?php endif; ?>

      <?php if ($next) : ?>
      <a class="chapter-nav__link" href="<?php echo get_permalink($next); ?>" style="text-align:right;">
        <div class="chapter-nav__label">Next &rarr;</div>
        <div class="chapter-nav__title"><?php echo esc_html($next->post_title); ?></div>
      </a>
      <?php endif; ?>
    </nav>
    <?php endif; ?>
  </article>
  <?php endwhile; ?>

  <?php goldilocks_newsletter_form(); ?>
</div>

<?php get_footer(); ?>
