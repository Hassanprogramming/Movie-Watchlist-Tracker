Feature: Movie Rating
  As a user
  I want to rate movies I've watched
  So that I can track my opinions

  Background:
    Given I am logged in as "test@gmail.com"

  Scenario: Rate a watched movie
    Given I have a movie "The Matrix" with status "watched"
    When I rate "The Matrix" with 5 stars
    Then the movie rating should be 5

  Scenario: Cannot rate unwatched movie
    Given I have a movie "Inception" with status "planned"
    When I try to rate "Inception" with 5 stars
    Then I should get error "You can only rate movies you have watched or movie not found"

  Scenario: Invalid rating (too high)
    Given I have a movie "The Matrix" with status "watched"
    When I try to rate "The Matrix" with 6 stars
    Then I should get error "Rating must be between 1 and 10"

  Scenario: Invalid rating (too low)
    Given I have a movie "The Matrix" with status "watched"
    When I try to rate "The Matrix" with 0 stars
    Then I should get error "Rating must be between 1 and 10"

  Scenario: Update existing rating
    Given I have a movie "The Matrix" with status "watched" and rating 3
    When I rate "The Matrix" with 4 stars
    Then the movie rating should be 4