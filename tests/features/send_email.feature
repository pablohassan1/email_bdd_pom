Feature: Send email via Roundcube webmail

  As a user
  I want to log in to Roundcube and send an email with an attachment
  So that I can verify the full email sending flow works correctly

  Scenario: Send an email with an attachment
    Given I am on the Roundcube login page
    When I log in with username "test@test.com" and password "test"
    Then I should see the inbox
    When I open the compose window
    And I fill in the recipient "recipient@test.com"
    And I fill in the subject with a unique value
    And I fill in the body "Hello,\n\nThis is an automated email sent via Playwright + BDD + POM.\n\nRegards,\nPlaywright"
    And I attach the file "test_attachment.txt"
    And I send the email
    Then the email should be sent successfully
    When I open the Sent folder
    Then the email should appear in the Sent folder