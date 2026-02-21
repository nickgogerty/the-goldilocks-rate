<?php
/**
 * Book Part Archive Template
 */
get_header();

$term = get_queried_object();
$part_number = $term->name;
$part_desc = $term->description;
?>

<div class="container">
  <header class="part-header">
    <div class="part-header__number"><?php echo esc_html($part_number); ?></div>
    <h1 class="part-header__title"><?php single_term_title(); ?></h1>
    <?php if ($part_desc) : ?>
      <p class="part-header__desc"><?php echo esc_html($part_desc); ?></p>
    <?php endif; ?>
  </header>

  <div class="chapter-list">
    <?php
    $chapters = goldilocks_get_chapters_by_part($term->slug);

    if ($chapters->have_posts()) :
      while ($chapters->have_posts()) : $chapters->the_post();
        $ch_num = get_post_meta(get_the_ID(), '_chapter_number', true);
        $ch_subtitle = get_post_meta(get_the_ID(), '_chapter_subtitle', true);
        $ch_graphics = get_post_meta(get_the_ID(), '_chapter_graphics', true);
        $graphic_count = $ch_graphics ? count(array_filter(explode("\n", $ch_graphics))) : 0;
    ?>
    <a class="chapter-list__item" href="<?php the_permalink(); ?>">
      <?php if ($ch_num) : ?>
        <div class="chapter-list__number">Chapter <?php echo esc_html($ch_num); ?></div>
      <?php endif; ?>
      <div class="chapter-list__title"><?php the_title(); ?></div>
      <?php if ($ch_subtitle) : ?>
        <div class="chapter-list__desc"><?php echo esc_html($ch_subtitle); ?></div>
      <?php endif; ?>
      <?php if ($graphic_count > 0) : ?>
        <div class="chapter-list__graphics"><?php echo $graphic_count; ?> interactive graphic<?php echo $graphic_count > 1 ? 's' : ''; ?></div>
      <?php endif; ?>
    </a>
    <?php
      endwhile;
      wp_reset_postdata();
    endif;
    ?>
  </div>
</div>

<?php get_footer(); ?>
