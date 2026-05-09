Feature: Movie Search
  As a user
  I want to search and list movies
  So that I can quickly find and track movies

  Scenario: Search movie by title
    Given movies exist: "The Matrix", "Inception", "Interstellar"
    When I search for "Inception"
    Then I should see "Inception"

  Scenario: List all movies
    Given movies exist: "The Matrix", "Inception", "Interstellar"
    When I list all movies
    Then I should see 3 movies

  Scenario: Filter watched movies
    Given movies exist:
      | title         | status        |
      | The Matrix    | watched       |
      | Inception     | want_to_watch |
    When I filter movies by status "watched"
    Then I should see "The Matrix"