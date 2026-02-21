<?php
/**
 * Default Page Template
 */
get_header();
?>

<div class="container">
  <?php while (have_posts()) : the_post(); ?>
  <article id="page-<?php the_ID(); ?>">
    <header class="chapter-header">
      <h1 class="chapter-header__title"><?php the_title(); ?></h1>
    </header>
    <div class="chapter-content">
      <?php the_content(); ?>
    </div>
  </article>
  <?php endwhile; ?>
</div>

<?php get_footer(); ?>
