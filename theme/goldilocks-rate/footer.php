  </main>

  <footer class="site-footer" role="contentinfo">
    <div class="container">
      <div>
        &copy; <?php echo date('Y'); ?> <?php echo esc_html(get_option('goldilocks_author_name', 'Network Economics')); ?>
        &middot;
        <span style="font-style:italic;">The Goldilocks Rate</span>
        &middot;
        JEL: <?php echo esc_html(get_option('goldilocks_jel_codes', 'E31, E52, D85, G12')); ?>
      </div>
      <nav class="footer-nav" role="navigation" aria-label="Footer">
        <?php
        wp_nav_menu([
          'theme_location' => 'footer',
          'container'      => false,
          'depth'          => 1,
          'fallback_cb'    => false,
        ]);
        ?>
      </nav>
    </div>
  </footer>

</div><!-- .site-container -->

<?php wp_footer(); ?>
</body>
</html>
