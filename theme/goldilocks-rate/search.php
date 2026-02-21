<?php get_header(); ?>

<div class="container">
  <header class="blog-header">
    <h1 class="blog-header__title">Search results for &ldquo;<?php echo get_search_query(); ?>&rdquo;</h1>
  </header>

  <div class="post-list">
    <?php if (have_posts()) : while (have_posts()) : the_post(); ?>
    <article class="post-item">
      <div class="post-item__date">
        <?php echo get_post_type() === 'chapter' ? 'Chapter' : get_the_date('j F Y'); ?>
      </div>
      <h2 class="post-item__title">
        <a href="<?php the_permalink(); ?>"><?php the_title(); ?></a>
      </h2>
      <div class="post-item__excerpt"><?php echo wp_trim_words(get_the_content(), 30); ?></div>
    </article>
    <?php endwhile; else : ?>
    <p style="padding:var(--space-2xl) 0;color:var(--color-ink-muted);">No results found. Try a different search term.</p>
    <?php endif; ?>
  </div>
</div>

<?php get_footer(); ?>
