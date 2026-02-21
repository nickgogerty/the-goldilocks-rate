<?php get_header(); ?>

<div class="container">
  <div style="padding:var(--space-3xl) 0;text-align:center;">
    <div class="text-caps text-accent" style="margin-bottom:var(--space-md);">404</div>
    <h1 style="font-size:2rem;margin-bottom:var(--space-md);">Page not found</h1>
    <p style="color:var(--color-ink-muted);max-width:400px;margin:0 auto;">
      The page you're looking for doesn't exist. Perhaps it drifted into the asset state.
    </p>
    <p style="margin-top:var(--space-xl);">
      <a href="<?php echo esc_url(home_url('/')); ?>" style="font-family:var(--font-sans);font-size:0.83rem;">&larr; Return to the Goldilocks zone</a>
    </p>
  </div>
</div>

<?php get_footer(); ?>
