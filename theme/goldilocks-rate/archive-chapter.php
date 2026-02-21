<?php
/**
 * Chapter Archive — All Chapters
 */
get_header();
?>

<div class="container">
  <header class="part-header">
    <div class="part-header__number">The Book</div>
    <h1 class="part-header__title">All Chapters</h1>
    <p class="part-header__desc">16 chapters across 5 parts, with 60 interactive graphics. A complete network-theoretic explanation of why currency systems converge on 2% inflation.</p>
  </header>

  <?php
  $parts = goldilocks_get_parts();

  if (!empty($parts) && !is_wp_error($parts)) :
    foreach ($parts as $part) :
      $chapters = goldilocks_get_chapters_by_part($part->slug);
      if (!$chapters->have_posts()) continue;
  ?>

  <section style="margin-bottom:var(--space-2xl);">
    <h2 style="font-size:1rem;border-top:2px solid var(--color-ink);padding-top:var(--space-md);margin-top:var(--space-xl);">
      <a href="<?php echo esc_url(get_term_link($part)); ?>" style="border:none;">
        <span class="text-accent" style="font-family:var(--font-sans);font-size:0.67rem;letter-spacing:0.12em;text-transform:uppercase;display:block;margin-bottom:2px;"><?php echo esc_html($part->name); ?></span>
        <?php echo esc_html($part->description ?: $part->name); ?>
      </a>
    </h2>

    <div class="chapter-list">
      <?php
      while ($chapters->have_posts()) : $chapters->the_post();
        $ch_num = get_post_meta(get_the_ID(), '_chapter_number', true);
        $ch_subtitle = get_post_meta(get_the_ID(), '_chapter_subtitle', true);
      ?>
      <a class="chapter-list__item" href="<?php the_permalink(); ?>">
        <?php if ($ch_num) : ?>
          <div class="chapter-list__number">Chapter <?php echo esc_html($ch_num); ?></div>
        <?php endif; ?>
        <div class="chapter-list__title"><?php the_title(); ?></div>
        <?php if ($ch_subtitle) : ?>
          <div class="chapter-list__desc"><?php echo esc_html($ch_subtitle); ?></div>
        <?php endif; ?>
      </a>
      <?php endwhile; wp_reset_postdata(); ?>
    </div>
  </section>

  <?php
    endforeach;
  endif;
  ?>
</div>

<?php get_footer(); ?>
