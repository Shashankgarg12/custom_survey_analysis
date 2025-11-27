from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SurveySurvey(models.Model):
    _inherit = 'survey.survey'

    enable_personality_analysis = fields.Boolean(string="Enable Personality Analysis")

    @api.model
    def create(self, vals):
        survey = super(SurveySurvey, self).create(vals)
        if survey.enable_personality_analysis:
            survey._check_question_in_section()
        return survey

    def write(self, vals):
        result = super(SurveySurvey, self).write(vals)
        if self.enable_personality_analysis:
            self._check_question_in_section()
        return result

    def _check_question_in_section(self):
        sec_q = {}
        for line in self.question_and_page_ids:
            if not line.page_id:
                continue
            title = line.page_id.title
            if title not in sec_q:
                sec_q[title] = []
            if len(sec_q[title]) >= 4:
                raise ValidationError('Each section (page) should have 4 questions only.')
            sec_q[title].append(line.title)
            print(f"{title}: {sec_q[title]}")



""" from odoo import api, fields, models
from odoo.exceptions import ValidationError


class SurveySurvey(models.Model):
    _inherit = 'survey.survey'

    limit_questions_per_page = fields.Boolean(
        string="Limit Questions Per Page",
        help="If enabled, each section/page can contain max 4 questions."
    )


class SurveyQuestion(models.Model):
    _inherit = 'survey.question'

    @api.model
    def create(self, vals):
        record = super().create(vals)
        record._check_question_limit()
        return record

    def write(self, vals):
        res = super().write(vals)
        self._check_question_limit()
        return res

    def _check_question_limit(self):
        '''
        Checks each section/page's question count.
        '''
        for question in self:
            survey = question.survey_id
            if not survey.limit_questions_per_page:
                continue

            # Count questions in the same page/section
            section = question.page_id
            if section:
                question_count = self.search_count([
                    ('page_id', '=', section.id),
                ])

                if question_count > 4:
                    raise ValidationError(
                        "This section already contains 4 questions.\n"
                        "You cannot add more questions."
                    )
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    
                    1. Install the Survey module. 
2. Add a Boolean field enable_personality_analysis to the survey.survey model. 
3. When enable_personality_analysis = True, modify survey behavior: Each section (page) should have 4 questions. Each question has 4 options (1–4). Validation rule: In a single section, a user cannot select the same answer number twice (e.g., if question 1 = “Option 1”, then the same option can’t be chosen for another question in that section).

"""
