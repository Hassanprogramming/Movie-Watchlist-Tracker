Feature: Authentication
  As a user
  I want to register and login
  So that I can use the movie tracking app

  Scenario: Successful registration
    When I register with email "newuser@test.com" and password "Password123!"
    Then I should receive a success message

  Scenario: Duplicate registration
    Given a user exists with email "existing@test.com" and password "Password123!"
    When I register with email "existing@test.com" and password "Password123!"
    Then I should get error "Email already registered"

  Scenario: Successful login
    Given a user exists with email "login@test.com" and password "Password123!"
    When I login with email "login@test.com" and password "Password123!"
    Then I should receive a JWT token

  Scenario: Login with wrong password
    Given a user exists with email "login@test.com" and password "Password123!"
    When I login with email "login@test.com" and password "WrongPass!"
    Then I should get error "Invalid credentials"

  Scenario: Login with non-existing email
    When I login with email "unknown@test.com" and password "Password123!"
    Then I should get error "Invalid credentials"