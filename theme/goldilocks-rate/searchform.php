<form role="search" method="get" class="search-form" action="<?php echo esc_url(home_url('/')); ?>">
  <label class="sr-only" for="search-field"><?php _e('Search', 'goldilocks-rate'); ?></label>
  <input type="search" id="search-field" class="newsletter__input" placeholder="Search&hellip;" value="<?php echo get_search_query(); ?>" name="s">
  <button type="submit" class="newsletter__button">Search</button>
</form>
