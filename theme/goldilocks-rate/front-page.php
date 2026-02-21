<?php
/**
 * Front Page Template — The Goldilocks Rate
 */
get_header();

// Try to find the book cover in media library first, fall back to theme asset
$cover_url = '';
$cover_query = new WP_Query([
    'post_type'      => 'attachment',
    'post_status'    => 'inherit',
    'posts_per_page' => 1,
    's'              => 'book-cover',
]);
if ($cover_query->have_posts()) {
    $cover_url = wp_get_attachment_url($cover_query->posts[0]->ID);
}
if (!$cover_url) {
    $cover_url = get_template_directory_uri() . '/assets/img/book-cover.png';
}
?>

<div class="hero-cover">
  <div class="hero-cover__inner">
    <div class="hero-cover__text">
      <div class="hero__label">Working Paper — Expanded Edition</div>
      <h1 class="hero__title">The Goldilocks Rate</h1>
      <p class="hero__subtitle">Why Currency Networks Converge on 2% Inflation</p>
      <p class="hero__meta">Protocol States, Medium Dimensions, and Agent-Based Flow Optimisation &middot; February 2026</p>
      <div class="hero__equation">&pi;* &asymp; g + &epsilon;</div>
      <a href="<?php echo esc_url(get_post_type_archive_link('chapter')); ?>" class="hero__cta">Read the book &rarr;</a>
    </div>
    <div class="hero-cover__image">
      <img src="<?php echo esc_url($cover_url); ?>" alt="The Goldilocks Rate — Book Cover" width="400" height="600" loading="eager" />
    </div>
  </div>
</div>

<div class="container">
  <div class="abstract">
    <div class="abstract__label">Abstract</div>
    <div class="abstract__text">
      <strong>Bottom line:</strong> The 2% inflation target was plucked from thin air by a New Zealand finance minister in 1988. Yet 60+ countries now use it. We explain why it works using network theory. Currency exists in one of three states&mdash;asset, currency, or wasting consumable&mdash;determined by the inflation rate relative to real growth. Every currency has two separable traits: protocol (the informational unit) and medium (its physical expression). An agent-based simulation shows the flow-maximising inflation rate equals real productivity growth plus a small buffer: <em>&pi;* &asymp; g + &epsilon;</em>. For developed economies at <em>g &asymp; 2%</em>, this yields <em>&pi;* &asymp; 2&ndash;2.5%</em>.
    </div>
    <div class="abstract__meta">
      JEL: E31, E52, D85, G12 &middot; 15 Chapters &middot; 60 Interactive Graphics
    </div>
  </div>
</div>

<div class="container">
  <div class="section-label">Contents</div>
</div>

<div class="container container--wide">
  <div class="parts-grid">
    <?php
    $parts_data = [
      [
        'number' => 'Part I',
        'slug'   => 'part-i',
        'title'  => 'The Nature of Money',
        'desc'   => 'What economies are, why everything is a potential currency, the three states of a currency protocol, and the separability of protocol from medium.',
        'chapters' => 'Chapters 1–4 &middot; 21 graphics',
      ],
      [
        'number' => 'Part II',
        'slug'   => 'part-ii',
        'title'  => 'The Dimensions of Currency',
        'desc'   => 'Ten dimensions that determine fitness, why zero intrinsic value is a feature not a flaw, and the electronic optimum.',
        'chapters' => 'Chapters 5–6 &middot; 7 graphics',
      ],
      [
        'number' => 'Part III',
        'slug'   => 'part-iii',
        'title'  => 'When Protocols Die',
        'desc'   => 'Winner-take-most dynamics, hyperinflation case studies, the 27-year lifespan, and the dollarisation paradox.',
        'chapters' => 'Chapters 7–10 &middot; 16 graphics',
      ],
      [
        'number' => 'Part IV',
        'slug'   => 'part-iv',
        'title'  => 'The Goldilocks Rate',
        'desc'   => 'How a TV interview became global policy, the mathematics of stability, and why 2% wins.',
        'chapters' => 'Chapters 11–13 &middot; 11 graphics',
      ],
      [
        'number' => 'Part V',
        'slug'   => 'part-v',
        'title'  => 'Implications and Futures',
        'desc'   => 'The end of monetary experimentation, stablecoin growth, CBDCs, and three scenarios for what comes after.',
        'chapters' => 'Chapters 14–15 &middot; 5 graphics',
      ],
    ];

    foreach ($parts_data as $part) :
      $term = get_term_by('slug', $part['slug'], 'book_part');
      $url = $term ? get_term_link($term) : '#';
    ?>
    <a class="part-card" href="<?php echo esc_url($url); ?>">
      <div class="part-card__number"><?php echo esc_html($part['number']); ?></div>
      <div class="part-card__title"><?php echo esc_html($part['title']); ?></div>
      <div class="part-card__desc"><?php echo esc_html($part['desc']); ?></div>
      <div class="part-card__chapters"><?php echo $part['chapters']; ?></div>
    </a>
    <?php endforeach; ?>
  </div>
</div>

<div class="container">
  <?php goldilocks_newsletter_form(); ?>
</div>

<?php get_footer(); ?>
