<?php
/**
 * Single Chapter Template — breadcrumbs, narrative transitions, shareable graphics
 */
get_header();

$chapter_number = get_post_meta(get_the_ID(), '_chapter_number', true);
$chapter_subtitle = get_post_meta(get_the_ID(), '_chapter_subtitle', true);
$chapter_order = get_post_meta(get_the_ID(), '_chapter_order', true);
$parts = get_the_terms(get_the_ID(), 'book_part');
$part = ($parts && !is_wp_error($parts)) ? $parts[0] : null;
$transition = goldilocks_get_chapter_transition(intval($chapter_number));
$prev = goldilocks_get_adjacent_chapter($chapter_order, 'prev');
$next = goldilocks_get_adjacent_chapter($chapter_order, 'next');
?>

<div class="reading-progress" id="reading-progress"></div>

<article class="chapter" id="post-<?php the_ID(); ?>">
  <div class="container">

    <?php echo goldilocks_breadcrumbs(); ?>

    <header class="chapter-header">
      <?php if ($part) : ?>
        <a href="<?php echo get_term_link($part); ?>" class="chapter-header__part"><?php echo esc_html($part->name); ?>: <?php echo esc_html($part->description); ?></a>
      <?php endif; ?>

      <?php if ($chapter_number) : ?>
        <div class="chapter-header__number">Chapter <?php echo esc_html($chapter_number); ?> of 15</div>
      <?php endif; ?>

      <h1 class="chapter-header__title"><?php the_title(); ?></h1>

      <?php if ($chapter_subtitle) : ?>
        <p class="chapter-header__summary"><?php echo esc_html($chapter_subtitle); ?></p>
      <?php endif; ?>
    </header>

    <div class="chapter-content">
      <?php the_content(); ?>
    </div>

    <?php if ($next && $transition && isset($transition['next_hook'])) : ?>
    <div class="narrative-transition">
      <div class="narrative-transition__line"></div>
      <p class="narrative-transition__text"><?php echo esc_html($transition['next_hook']); ?></p>
      <a class="narrative-transition__cta" href="<?php echo get_permalink($next->ID); ?>">
        Continue to Chapter <?php echo get_post_meta($next->ID, '_chapter_number', true); ?>: <?php echo esc_html($next->post_title); ?> &rarr;
      </a>
    </div>
    <?php endif; ?>

    <nav class="chapter-nav" aria-label="Chapter navigation">
      <?php if ($prev) :
        $prev_num = get_post_meta($prev->ID, '_chapter_number', true);
      ?>
      <a class="chapter-nav__link" href="<?php echo get_permalink($prev->ID); ?>">
        <div class="chapter-nav__label">&larr; Chapter <?php echo esc_html($prev_num); ?></div>
        <div class="chapter-nav__title"><?php echo esc_html($prev->post_title); ?></div>
      </a>
      <?php else : ?>
      <a class="chapter-nav__link" href="<?php echo home_url('/'); ?>">
        <div class="chapter-nav__label">&larr; Home</div>
        <div class="chapter-nav__title">The Goldilocks Rate</div>
      </a>
      <?php endif; ?>

      <?php if ($next) :
        $next_num = get_post_meta($next->ID, '_chapter_number', true);
      ?>
      <a class="chapter-nav__link chapter-nav__link--next" href="<?php echo get_permalink($next->ID); ?>">
        <div class="chapter-nav__label">Chapter <?php echo esc_html($next_num); ?> &rarr;</div>
        <div class="chapter-nav__title"><?php echo esc_html($next->post_title); ?></div>
      </a>
      <?php else : ?>
      <a class="chapter-nav__link chapter-nav__link--next" href="<?php echo home_url('/'); ?>">
        <div class="chapter-nav__label">Finished &rarr;</div>
        <div class="chapter-nav__title">Back to overview</div>
      </a>
      <?php endif; ?>
    </nav>

  </div>
</article>

<?php get_footer(); ?>
