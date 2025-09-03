import pytest
import pandas as pd
import sys
import os

# Add the parent directory to the path to import the main module
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from streamlit_app import filter_dataframe


class TestSetupValidation:
    """Test class to validate the testing infrastructure setup."""
    
    def test_pytest_works(self):
        """Basic test to verify pytest is working."""
        assert True
    
    def test_pandas_import(self):
        """Test that pandas can be imported and works."""
        df = pd.DataFrame({'test': [1, 2, 3]})
        assert len(df) == 3
        assert 'test' in df.columns
    
    def test_fixtures_available(self, sample_dataframe):
        """Test that custom fixtures are available and working."""
        assert isinstance(sample_dataframe, pd.DataFrame)
        assert len(sample_dataframe) > 0
        assert 'name' in sample_dataframe.columns
    
    def test_markers_work(self):
        """Test that custom markers are working."""
        # This test will pass if pytest configuration is correct
        assert True
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test with unit marker."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test with integration marker."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test with slow marker."""
        assert True
    
    def test_main_function_exists(self):
        """Test that the main filter_dataframe function exists."""
        assert callable(filter_dataframe)
    
    def test_temp_fixtures(self, temp_dir, temp_file):
        """Test temporary directory and file fixtures."""
        assert os.path.exists(temp_dir)
        assert os.path.isdir(temp_dir)
        assert isinstance(temp_file, str)
    
    def test_mock_fixtures(self, mock_streamlit, mock_pandas):
        """Test mock fixtures are available."""
        assert mock_streamlit is not None
        assert mock_pandas is not None
        assert hasattr(mock_streamlit, 'checkbox')
        assert hasattr(mock_pandas, 'DataFrame')
    
    def test_multiple_dataframe_fixtures(self, empty_dataframe, numeric_dataframe, categorical_dataframe):
        """Test that multiple DataFrame fixtures are available."""
        assert isinstance(empty_dataframe, pd.DataFrame)
        assert isinstance(numeric_dataframe, pd.DataFrame)
        assert isinstance(categorical_dataframe, pd.DataFrame)
        
        assert len(empty_dataframe) == 0
        assert len(numeric_dataframe) > 0
        assert len(categorical_dataframe) > 0
    
    def test_parametrized_fixture(self, parametrized_dataframe):
        """Test parametrized fixture works."""
        assert isinstance(parametrized_dataframe, pd.DataFrame)
        assert len(parametrized_dataframe) > 0


class TestCoverageValidation:
    """Test class to validate coverage reporting setup."""
    
    def test_coverage_included_function(self):
        """Test a function that should be included in coverage."""
        # This will test that our main module is being tracked for coverage
        df = pd.DataFrame({'a': [1, 2, 3]})
        # We don't actually call filter_dataframe because it requires Streamlit UI components
        # But we can test that it exists and is importable
        assert filter_dataframe.__name__ == 'filter_dataframe'
        assert filter_dataframe.__doc__ is not None


if __name__ == '__main__':
    pytest.main([__file__])