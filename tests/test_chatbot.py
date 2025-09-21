import os
import sys
import asyncio
import pytest
import json
from unittest.mock import Mock, patch, AsyncMock

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from chatbot import JobGuidanceChatbot, JobRoleInfo, PreparationPlan, MasterKeyPlan

class TestJobGuidanceChatbot:
    """Test suite for JobGuidanceChatbot"""
    
    @pytest.fixture
    def chatbot(self):
        """Create a chatbot instance for testing"""
        with patch.dict(os.environ, {'GEMINI_API_KEY': 'test_key'}):
            with patch('google.generativeai.configure'):
                with patch('google.generativeai.GenerativeModel'):
                    return JobGuidanceChatbot()
    
    @pytest.fixture
    def sample_job_info(self):
        """Sample job info for testing"""
        return JobRoleInfo(
            role="Software Developer",
            description="Designs and develops software applications",
            required_skills=["Python", "JavaScript", "Problem-solving"],
            qualifications=["Computer Science degree", "2+ years experience"],
            career_path=["Junior", "Mid-level", "Senior", "Lead"],
            industry_trends=["AI integration", "Cloud computing"],
            salary_range="$60,000 - $120,000",
            growth_opportunities=["Team lead", "Architect"]
        )
    
    def test_initialization(self, chatbot):
        """Test chatbot initialization"""
        assert chatbot is not None
        assert chatbot.chat_history == []
        assert chatbot.api_key == 'test_key'
    
    def test_initialization_without_api_key(self):
        """Test that chatbot raises error without API key"""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="GEMINI_API_KEY not found"):
                JobGuidanceChatbot()
    
    def test_log_interaction(self, chatbot):
        """Test interaction logging"""
        chatbot._log_interaction("test input", "test response")
        
        assert len(chatbot.chat_history) == 1
        assert chatbot.chat_history[0]["user_input"] == "test input"
        assert "timestamp" in chatbot.chat_history[0]
    
    @pytest.mark.asyncio
    async def test_get_job_role_info_success(self, chatbot):
        """Test successful job role information retrieval"""
        mock_response = Mock()
        mock_response.text = '''\n        {\n            "role": "Software Developer",\n            "description": "Develops software applications",\n            "required_skills": ["Python", "JavaScript"],\n            "qualifications": ["CS degree"],\n            "career_path": ["Junior", "Senior"],\n            "industry_trends": ["AI", "Cloud"],\n            "salary_range": "$60k-120k",\n            "growth_opportunities": ["Lead", "Architect"]\n        }\n        '''\n        \n        with patch.object(chatbot.model, 'generate_content', return_value=mock_response):\n            result = await chatbot.get_job_role_info("Software Developer")\n            \n            assert isinstance(result, JobRoleInfo)\n            assert result.role == "Software Developer"\n            assert "Python" in result.required_skills\n    \n    @pytest.mark.asyncio\n    async def test_get_job_role_info_api_error(self, chatbot):
        """Test job role info with API error (should return default)"""
        with patch.object(chatbot.model, 'generate_content', side_effect=Exception("API Error")):\n            result = await chatbot.get_job_role_info("Software Developer")\n            \n            assert isinstance(result, JobRoleInfo)\n            assert result.role == "Software Developer"
            assert result.description == "Professional role in Software Developer field"
    
    @pytest.mark.asyncio
    async def test_generate_preparation_plan_success(self, chatbot, sample_job_info):
        """Test successful preparation plan generation"""
        mock_response = Mock()
        mock_response.text = '''\n        {\n            "timeline": "3-6 months",\n            "key_topics": ["Python", "Algorithms"],\n            "resources": {\n                "books": ["Clean Code"],\n                "online_courses": ["Coursera Python"],\n                "certifications": ["AWS"],\n                "websites": ["Stack Overflow"],\n                "tools": ["VS Code"]\n            },\n            "projects": ["Web app", "API"],\n            "networking_opportunities": ["Meetups"],\n            "milestones": [\n                {"month": "Month 1", "goal": "Learn basics"},\n                {"month": "Month 2", "goal": "Build project"}\n            ]\n        }\n        '''\n        \n        with patch.object(chatbot.model, 'generate_content', return_value=mock_response):\n            result = await chatbot.generate_preparation_plan("Software Developer", sample_job_info)\n            \n            assert isinstance(result, PreparationPlan)\n            assert result.timeline == "3-6 months"\n            assert "Python" in result.key_topics\n            assert len(result.milestones) == 2
    
    @pytest.mark.asyncio\n    async def test_generate_master_key_plan_success(self, chatbot):
        """Test successful Master Key Plan generation"""
        mock_response = Mock()
        mock_response.text = '''\n        {\n            "interview_questions": [\n                {"question": "Tell me about yourself", "best_practice": "Be concise"}\n            ],\n            "resume_tips": ["Tailor to job"],\n            "portfolio_guidelines": ["Show best work"],\n            "communication_strategies": ["Be clear"],\n            "assessment_tips": ["Practice coding"]\n        }\n        '''\n        \n        with patch.object(chatbot.model, 'generate_content', return_value=mock_response):\n            result = await chatbot.generate_master_key_plan("Software Developer")\n            \n            assert isinstance(result, MasterKeyPlan)\n            assert len(result.interview_questions) == 1\n            assert "Tailor to job" in result.resume_tips
    
    def test_get_motivational_message(self, chatbot):
        """Test motivational message generation"""
        message = chatbot.get_motivational_message()
        
        assert isinstance(message, str)
        assert len(message) > 0
        # Should contain emoji and encouraging text
        assert any(emoji in message for emoji in ["🌟", "💪", "🚀", "✨"])
    
    @pytest.mark.asyncio
    async def test_chat_response(self, chatbot):
        """Test general chat response"""
        mock_response = Mock()
        mock_response.text = "Here's some helpful career advice..."
        
        with patch.object(chatbot.model, 'generate_content', return_value=mock_response):\n            response = await chatbot.chat_response("How do I prepare for interviews?")
            \n            assert response == "Here's some helpful career advice..."
            assert len(chatbot.chat_history) == 1
    
    def test_save_chat_history(self, chatbot, tmp_path):
        """Test chat history saving"""
        # Add some test interactions
        chatbot._log_interaction("test question", "test answer")
        
        # Mock the data directory
        with patch('os.makedirs'):
            with patch('builtins.open', create=True) as mock_open:
                mock_file = Mock()
                mock_open.return_value.__enter__.return_value = mock_file
                
                chatbot.save_chat_history("test.json")
                
                mock_open.assert_called_once()
                mock_file.__enter__.assert_called_once()
    
    def test_display_methods_no_errors(self, chatbot, sample_job_info):
        """Test that display methods run without errors"""
        from io import StringIO
        import sys
        
        # Capture output to avoid cluttering test results
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            # Test job info display
            chatbot.display_job_info(sample_job_info)
            
            # Test preparation plan display
            prep_plan = PreparationPlan(
                timeline="3-6 months",
                key_topics=["Python"],
                resources={"books": ["Test book"]},
                projects=["Test project"],
                networking_opportunities=["Meetup"],
                milestones=[{"month": "Month 1", "goal": "Learn"}]
            )
            chatbot.display_preparation_plan(prep_plan)
            
            # Test master key plan display
            master_plan = MasterKeyPlan(
                interview_questions=[{"question": "Test?", "best_practice": "Answer well"}],
                resume_tips=["Be concise"],
                portfolio_guidelines=["Show best work"],
                communication_strategies=["Be clear"],
                assessment_tips=["Practice"]
            )
            chatbot.display_master_key_plan(master_plan)
            
        finally:
            sys.stdout = sys.__stdout__


class TestFeedbackCollection:
    """Test suite for feedback collection functionality"""
    
    def test_feedback_data_structure(self):
        """Test that feedback data has proper structure"""
        feedback_data = {
            "user_id": "test_user",
            "session_id": "test_session",
            "job_role": "Software Developer",
            "satisfaction_rating": 5,
            "helpful_features": ["job_analysis", "preparation_plan"],
            "suggestions": "More industry-specific examples",
            "timestamp": "2024-01-01T00:00:00"
        }
        
        # Verify required fields
        required_fields = ["user_id", "session_id", "satisfaction_rating", "timestamp"]
        for field in required_fields:
            assert field in feedback_data
        
        # Verify data types
        assert isinstance(feedback_data["satisfaction_rating"], int)
        assert 1 <= feedback_data["satisfaction_rating"] <= 5
        assert isinstance(feedback_data["helpful_features"], list)


class TestIntegration:
    """Integration tests for the complete workflow"""
    
    @pytest.mark.asyncio
    async def test_complete_workflow(self):
        """Test complete job guidance workflow"""
        with patch.dict(os.environ, {'GEMINI_API_KEY': 'test_key'}):
            with patch('google.generativeai.configure'):
                with patch('google.generativeai.GenerativeModel'):
                    chatbot = JobGuidanceChatbot()
                    
                    # Mock all API responses
                    job_info_response = Mock()
                    job_info_response.text = '''\n                    {\n                        "role": "Data Scientist",\n                        "description": "Analyzes data to extract insights",\n                        "required_skills": ["Python", "Statistics", "Machine Learning"],\n                        "qualifications": ["Masters in Data Science", "3+ years experience"],\n                        "career_path": ["Junior Data Scientist", "Data Scientist", "Senior Data Scientist", "Lead Data Scientist"],\n                        "industry_trends": ["AutoML", "Big Data", "AI Ethics"],\n                        "salary_range": "$70,000 - $150,000",\n                        "growth_opportunities": ["Data Science Manager", "Chief Data Officer"]\n                    }\n                    '''
                    
                    prep_plan_response = Mock()
                    prep_plan_response.text = '''\n                    {\n                        "timeline": "3-6 months",\n                        "key_topics": ["Python Programming", "Statistics", "Machine Learning"],\n                        "resources": {\n                            "books": ["Python for Data Analysis"],\n                            "online_courses": ["Coursera ML Course"],\n                            "certifications": ["Google Data Analytics"],\n                            "websites": ["Kaggle"],\n                            "tools": ["Jupyter", "Pandas"]\n                        },\n                        "projects": ["Predictive Model", "Data Visualization"],\n                        "networking_opportunities": ["Data Science Meetups"],\n                        "milestones": [\n                            {"month": "Month 1", "goal": "Learn Python basics"},\n                            {"month": "Month 2", "goal": "Complete first project"}\n                        ]\n                    }\n                    '''
                    
                    master_plan_response = Mock()
                    master_plan_response.text = '''\n                    {\n                        "interview_questions": [\n                            {"question": "Explain a machine learning algorithm", "best_practice": "Use concrete examples"}\n                        ],\n                        "resume_tips": ["Highlight quantifiable results"],\n                        "portfolio_guidelines": ["Include end-to-end projects"],\n                        "communication_strategies": ["Explain technical concepts simply"],\n                        "assessment_tips": ["Practice coding challenges"]\n                    }\n                    '''
                    
                    with patch.object(chatbot.model, 'generate_content', side_effect=[
                        job_info_response, prep_plan_response, master_plan_response
                    ]):\n                        # Test complete workflow
                        job_info = await chatbot.get_job_role_info("Data Scientist")
                        assert job_info.role == "Data Scientist"
                        
                        prep_plan = await chatbot.generate_preparation_plan("Data Scientist", job_info)
                        assert prep_plan.timeline == "3-6 months"
                        
                        master_plan = await chatbot.generate_master_key_plan("Data Scientist")
                        assert len(master_plan.interview_questions) == 1
                        
                        # Test motivational message
                        message = chatbot.get_motivational_message()
                        assert isinstance(message, str)
                        
                        # Verify workflow completed successfully
                        assert True  # If we reach here, workflow completed


if __name__ == "__main__":
    pytest.main([__file__, "-v"])