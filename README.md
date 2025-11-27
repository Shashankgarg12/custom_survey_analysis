# custom_survey_analysis

Custom Survey Analysis Module
This module enhances Odoo's Survey functionality with personality analysis features, adding structured validation for accurate assessments across all versions.

Key Features
Adds enable_personality_analysis checkbox field to survey configuration
When enabled: Each survey section limits to exactly 4 questions with 4 numbered options (1-4)
Enforces validation: No duplicate answer numbers within the same section (users can't select "1" twice per page)

Setup Steps
Install Survey module via Apps (search "Survey" > Install)
Add custom_survey_analysis module to your addons path and update app list
Install the module; it automatically extends survey.survey model
Create/edit surveys and check "Enable Personality Analysis" to activate rules

Usage Guide
Build sections with precisely 4 questions, each with options labeled 1, 2, 3, 4
Form validation prevents submission if same number is selected multiple times in one section
Use the survey's Test mode to verify behavior before customer deployment
