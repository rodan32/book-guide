# Project TODO

- [x] Confirm reusable author → books → characters, places, plot points, relationships data model exists in source code.
- [x] Populate launch data for Fyodor Dostoevsky with Crime and Punishment, The Brothers Karamazov, and Demons.
- [x] Include accurate major character descriptions, roles, and key traits for each launch book.
- [x] Include accurate key place descriptions and narrative significance for each launch book.
- [x] Include accurate section-by-section plot summaries for each launch book.
- [x] Include structured relationship index entries connecting characters, places, and plot elements for each launch book.
- [x] Add named future expansion placeholders for Cormac McCarthy and Gene Wolfe without changing navigation structure.
- [x] Implement backend procedures for listing books, retrieving a book by slug, full-text search, and relationship lookup.
- [x] Implement book-title-first top navigation for the three Dostoevsky novels.
- [x] Implement home page with editorial magazine hero and expansion-ready framing.
- [x] Implement book guide page with characters, places, plot points, and relationships sections.
- [x] Implement full-text search UI across characters, places, and plot points with linked results.
- [x] Implement relationship index as a readable structured graph/table per book.
- [x] Apply minimalist cream, bright, high-readability editorial magazine design with large serif typography.
- [x] Ensure responsive layout, keyboard focus states, high contrast, and large accessible text.
- [x] Add or update Vitest coverage for literary data, search, and router behavior.
- [x] Run type checks, tests, and build validation successfully.
- [x] Save a final checkpoint after completed implementation.
- [ ] Deploy the site after checkpoint is ready.
- [ ] Deliver deployed URL and concise implementation summary.

## Scope Notes

The first release is Dostoevsky-focused but the framework must be author-scoped and book-title-first in the interface. Cormac McCarthy and Gene Wolfe are explicit future expansion targets and should be represented as planned additions without requiring structural code changes later.

## Design Notes

The approved style is **editorial_magazine**: minimalist cream background, massive Didone-style serif headline, lighter serif subheadings, fine geometric lines, small spaced sans-serif labels, generous negative space, asymmetrical balance, and bright readable pages rather than a dark theme.
- [x] Wire BookGuide tab state to URL hash so search-result links open the correct category tab (#characters, #places, #plot, #relationships) and update the hash when tabs change.
- [x] Add coverage or validation for category-specific search result href behavior and book-page tab activation from URL hash.
- [x] Add pure validation coverage proving book guide tab selection initializes from URL hashes and maps #characters, #places, #plot, and #relationships correctly.
- [x] Add a component-level Vitest test proving BookGuide initializes its active tab from window.location.hash and updates from hashchange events for category hashes.
- [ ] Deploy the checkpointed site with public visibility as confirmed by the user.
- [ ] Create a public GitHub repository named book-guide.
- [ ] Push the completed project code to the public book-guide GitHub repository.
- [ ] Verify the deployed public site URL and GitHub repository URL before final delivery.
