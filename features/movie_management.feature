Feature: Movie Management
  As a user
  I want to add and manage movies
  So that I can keep track of what I watch

  Scenario: Add new movie
    When I add a movie "Interstellar"
    Then the movie "Interstellar" should exist

  Scenario: Add duplicate movie
    Given a movie "Inception" exists
    When I add a movie "Inception"
    Then I should get error "Movie already exists"

  Scenario: Update movie status
    Given a movie "Matrix" exists with status "planned"
    When I update "Matrix" status to "watched"
    Then the status of "Matrix" should be "watched"

  Scenario: Delete a movie
    Given a movie "Avatar" exists
    When I delete movie "Avatar"
    Then the movie "Avatar" should not exist