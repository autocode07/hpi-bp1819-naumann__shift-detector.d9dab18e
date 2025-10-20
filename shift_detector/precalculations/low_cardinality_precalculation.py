import pandas as pd

from shift_detector.precalculations.precalculation import Precalculation
from shift_detector.utils.column_management import ColumnType
from shift_detector.utils.column_management import is_categorical


class LowCardinalityPrecalculation(Precalculation):

    def __eq__(self, other):
        """TODO: Implement this function"""
        return isinstance(other, LowCardinalityPrecalculation)

    def __hash__(self):
        """TODO: Implement this function"""
        return hash(LowCardinalityPrecalculation)

    def process(self, store):
        """TODO: Implement this function"""
        # Get the dataframe from the store
        df = store.get_dataframe()
        
        # Find columns that are categorical or have low cardinality
        low_cardinality_columns = []
        for column in df.columns:
            if is_categorical(df[column]) or df[column].dtype == 'object':
                # Consider it low cardinality if unique values are less than some threshold
                # or if it's already categorical
                unique_count = df[column].nunique()
                if unique_count <= 50:  # threshold for low cardinality
                    low_cardinality_columns.append(column)
        
        # Process each low cardinality column
        results = {}
        for column in low_cardinality_columns:
            # Calculate value counts and proportions for each categorical column
            value_counts = df[column].value_counts()
            proportions = df[column].value_counts(normalize=True)
            
            results[column] = {
                'value_counts': value_counts,
                'proportions': proportions,
                'unique_values': df[column].unique(),
                'column_type': ColumnType.CATEGORICAL
            }
        
        # Store the results back in the store
        store.set_precalculation_result('low_cardinality', results)
        
        return results
