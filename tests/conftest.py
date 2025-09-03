import pytest
import pandas as pd
import tempfile
import os
from unittest.mock import Mock


@pytest.fixture
def sample_dataframe():
    """Fixture that provides a sample pandas DataFrame for testing."""
    return pd.DataFrame({
        'name': ['Alice', 'Bob', 'Charlie', 'Diana'],
        'age': [25, 30, 35, 28],
        'city': ['New York', 'Los Angeles', 'Chicago', 'Houston'],
        'score': [85.5, 92.0, 78.3, 88.7],
        'date': pd.to_datetime(['2023-01-01', '2023-02-15', '2023-03-10', '2023-04-22'])
    })


@pytest.fixture
def empty_dataframe():
    """Fixture that provides an empty pandas DataFrame."""
    return pd.DataFrame()


@pytest.fixture
def numeric_dataframe():
    """Fixture that provides a DataFrame with only numeric columns."""
    return pd.DataFrame({
        'col1': [1, 2, 3, 4, 5],
        'col2': [10.1, 20.2, 30.3, 40.4, 50.5],
        'col3': [100, 200, 300, 400, 500]
    })


@pytest.fixture
def categorical_dataframe():
    """Fixture that provides a DataFrame with categorical columns."""
    df = pd.DataFrame({
        'category': ['A', 'B', 'A', 'C', 'B'],
        'size': ['small', 'medium', 'large', 'small', 'medium']
    })
    df['category'] = df['category'].astype('category')
    df['size'] = df['size'].astype('category')
    return df


@pytest.fixture
def datetime_dataframe():
    """Fixture that provides a DataFrame with datetime columns."""
    return pd.DataFrame({
        'date1': pd.date_range('2023-01-01', periods=5, freq='D'),
        'date2': pd.date_range('2023-06-01', periods=5, freq='W'),
        'value': [1, 2, 3, 4, 5]
    })


@pytest.fixture
def mixed_types_dataframe():
    """Fixture that provides a DataFrame with mixed data types."""
    return pd.DataFrame({
        'string_col': ['apple', 'banana', 'cherry', 'date'],
        'int_col': [1, 2, 3, 4],
        'float_col': [1.1, 2.2, 3.3, 4.4],
        'bool_col': [True, False, True, False],
        'date_col': pd.date_range('2023-01-01', periods=4, freq='D')
    })


@pytest.fixture
def temp_dir():
    """Fixture that provides a temporary directory."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield temp_dir


@pytest.fixture
def temp_file():
    """Fixture that provides a temporary file."""
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        yield temp_file.name
    os.unlink(temp_file.name)


@pytest.fixture
def mock_streamlit():
    """Fixture that provides a mock streamlit module."""
    mock_st = Mock()
    
    # Mock common streamlit functions
    mock_st.checkbox = Mock(return_value=True)
    mock_st.multiselect = Mock(return_value=[])
    mock_st.columns = Mock(return_value=(Mock(), Mock()))
    mock_st.slider = Mock(return_value=(0, 100))
    mock_st.date_input = Mock(return_value=())
    mock_st.text_input = Mock(return_value="")
    mock_st.container = Mock()
    mock_st.dataframe = Mock()
    mock_st.title = Mock()
    mock_st.write = Mock()
    
    return mock_st


@pytest.fixture
def mock_pandas():
    """Fixture that provides mock pandas functions."""
    mock_pd = Mock()
    mock_pd.DataFrame = pd.DataFrame
    mock_pd.to_datetime = pd.to_datetime
    mock_pd.read_csv = Mock()
    return mock_pd


@pytest.fixture(autouse=True)
def reset_environment():
    """Fixture that resets the environment before each test."""
    yield
    # Cleanup code can go here if needed


@pytest.fixture
def large_dataframe():
    """Fixture that provides a large DataFrame for performance testing."""
    return pd.DataFrame({
        'id': range(1000),
        'value': [i * 2 for i in range(1000)],
        'category': ['A'] * 500 + ['B'] * 500
    })


@pytest.fixture(params=[
    pd.DataFrame({'col': [1, 2, 3]}),
    pd.DataFrame({'col': ['a', 'b', 'c']}),
    pd.DataFrame({'col': pd.date_range('2023-01-01', periods=3)})
])
def parametrized_dataframe(request):
    """Parametrized fixture that provides different types of DataFrames."""
    return request.param