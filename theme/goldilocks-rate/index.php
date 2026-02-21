<?php
/**
 * Blog / Journal Index
 */
get_header();
?>

<div class="container">
  <header class="blog-header">
    <h1 class="blog-header__title">Journal</h1>
  </header>

  <div class="post-list">
    <?php if (have_posts()) : while (have_posts()) : the_post(); ?>
    <article class="post-item">
      <div class="post-item__date"><?php echo get_the_date('j F Y'); ?></div>
      <h2 class="post-item__title">
        <a href="<?php the_permalink(); ?>"><?php the_title(); ?></a>
      </h2>
      <?php if (has_excerpt()) : ?>
        <div class="post-item__excerpt"><?php the_excerpt(); ?></div>
      <?php else : ?>
        <div class="post-item__excerpt"><?php echo wp_trim_words(get_the_content(), 30); ?></div>
      <?php endif; ?>
    </article>
    <?php endwhile; ?>

    <div style="padding:var(--space-xl) 0;">
      <?php the_posts_pagination([
        'prev_text' => '&larr; Older',
        'next_text' => 'Newer &rarr;',
      ]); ?>
    </div>

    <?php else : ?>
    <p style="padding:var(--space-2xl) 0;color:var(--color-ink-muted);">No posts yet. Check back for research updates and commentary.</p>
    <?php endif; ?>
  </div>

  <?php goldilocks_newsletter_form(); ?>
</div>

<?php get_footer(); ?>
