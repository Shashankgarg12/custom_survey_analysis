from odoo import models, fields, api
from odoo.exceptions import UserError
class SurveyUserInput(models.Model):
    _inherit = "survey.user_input"
    

    def write(self, vals):
        for record in self:
            if record.survey_id.enable_personality_analysis:
                answers = record.user_input_line_ids
                section_map = {}
                for ans in answers:
                    section = ans.question_id.page_id 
                    selected_option = ans.suggested_answer_id.value
                    if not selected_option:  
                        continue 
                    if section.id not in section_map:
                        section_map[section.id] = []
                    if selected_option in section_map[section.id]:
                        raise UserError(
                            f"If you select option '{selected_option}' for a question in section '{section.title}', you cannot select the same option again for any other question in the same group."
                        )
                    section_map[section.id].append(selected_option)
        res = super(SurveyUserInput, self).write(vals)
        return res
