"""
Apriori and FP-Growth Algorithm Implementations using mlxtend library
This module provides wrapper classes for the Apriori and FP-Growth algorithms.
Author: [Your Name]
Course: CS634 - Data Mining
"""

import pandas as pd
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules
from mlxtend.preprocessing import TransactionEncoder

class AprioriAlgorithm:
    """
    Apriori algorithm implementation using mlxtend library.
    """
    
    def __init__(self, filename):
        """
        Initialize the Apriori algorithm with transaction data.
        
        Args:
            filename (str): Path to CSV file containing transactions
        """
        self.filename = filename
        self.transactions = self._load_transactions()
        self.df_encoded = self._encode_transactions()
        self.frequent_itemsets = None
        
    def _load_transactions(self):
        """
        Load transactions from CSV file.
        CSV Format: TransactionID, Transaction (items comma-separated)
        
        Returns:
            list: List of transactions (lists of items)
        """
        try:
            df = pd.read_csv(self.filename)
            transactions = []
            
            # CSV format: TransactionID, Transaction
            for idx, row in df.iterrows():
                transaction_str = row['Transaction']
                
                if pd.notna(transaction_str) and transaction_str != '':
                    # Split by comma and strip whitespace
                    items = []
                    for item in transaction_str.split(','):
                        item = item.strip()
                        if item:
                            items.append(item)
                    
                    if items:
                        transactions.append(items)
            
            return transactions
        except Exception as e:
            print(f"Error loading transactions: {e}")
            raise
    
    def _encode_transactions(self):
        """
        Encode transactions into binary format for mlxtend.
        
        Returns:
            DataFrame: One-hot encoded transaction dataframe
        """
        te = TransactionEncoder()
        te_ary = te.fit(self.transactions).transform(self.transactions)
        df = pd.DataFrame(te_ary, columns=te.columns_)
        return df
    
    def find_frequent_itemsets(self, min_support):
        """
        Find frequent itemsets using Apriori algorithm.
        
        Args:
            min_support (float): Minimum support threshold
            
        Returns:
            DataFrame: Frequent itemsets with support values
        """
        print(f"\nRunning Apriori algorithm...")
        print(f"Minimum support: {min_support}")
        
        self.frequent_itemsets = apriori(
            self.df_encoded, 
            min_support=min_support, 
            use_colnames=True
        )
        
        print(f"Found {len(self.frequent_itemsets)} frequent itemsets")
        
        return self.frequent_itemsets
    
    def generate_rules(self, min_confidence):
        """
        Generate association rules from frequent itemsets.
        
        Args:
            min_confidence (float): Minimum confidence threshold
            
        Returns:
            DataFrame: Association rules with metrics
        """
        if self.frequent_itemsets is None or len(self.frequent_itemsets) == 0:
            print("No frequent itemsets found. Cannot generate rules.")
            return pd.DataFrame()
        
        print(f"\nGenerating association rules...")
        print(f"Minimum confidence: {min_confidence}")
        
        try:
            rules = association_rules(
                self.frequent_itemsets, 
                metric="confidence", 
                min_threshold=min_confidence
            )
            
            print(f"Generated {len(rules)} association rules")
            
            return rules
        except ValueError as e:
            print(f"No rules generated: {e}")
            return pd.DataFrame()
    
    def get_statistics(self):
        """
        Get statistics about the loaded data.
        
        Returns:
            dict: Dictionary containing statistics
        """
        stats = {
            'num_transactions': len(self.transactions),
            'num_unique_items': len(self.df_encoded.columns),
            'avg_transaction_size': sum(len(t) for t in self.transactions) / len(self.transactions) if self.transactions else 0
        }
        return stats


class FPGrowthAlgorithm:
    """
    FP-Growth algorithm implementation using mlxtend library.
    """
    
    def __init__(self, filename):
        """
        Initialize the FP-Growth algorithm with transaction data.
        
        Args:
            filename (str): Path to CSV file containing transactions
        """
        self.filename = filename
        self.transactions = self._load_transactions()
        self.df_encoded = self._encode_transactions()
        self.frequent_itemsets = None
        
    def _load_transactions(self):
        """
        Load transactions from CSV file.
        CSV Format: TransactionID, Transaction (items comma-separated)
        
        Returns:
            list: List of transactions (lists of items)
        """
        try:
            df = pd.read_csv(self.filename)
            transactions = []
            
            # CSV format: TransactionID, Transaction
            for idx, row in df.iterrows():
                transaction_str = row['Transaction']
                
                if pd.notna(transaction_str) and transaction_str != '':
                    # Split by comma and strip whitespace
                    items = []
                    for item in transaction_str.split(','):
                        item = item.strip()
                        if item:
                            items.append(item)
                    
                    if items:
                        transactions.append(items)
            
            return transactions
        except Exception as e:
            print(f"Error loading transactions: {e}")
            raise
    
    def _encode_transactions(self):
        """
        Encode transactions into binary format for mlxtend.
        
        Returns:
            DataFrame: One-hot encoded transaction dataframe
        """
        te = TransactionEncoder()
        te_ary = te.fit(self.transactions).transform(self.transactions)
        df = pd.DataFrame(te_ary, columns=te.columns_)
        return df
    
    def find_frequent_itemsets(self, min_support):
        """
        Find frequent itemsets using FP-Growth algorithm.
        
        Args:
            min_support (float): Minimum support threshold
            
        Returns:
            DataFrame: Frequent itemsets with support values
        """
        print(f"\nRunning FP-Growth algorithm...")
        print(f"Minimum support: {min_support}")
        
        self.frequent_itemsets = fpgrowth(
            self.df_encoded, 
            min_support=min_support, 
            use_colnames=True
        )
        
        print(f"Found {len(self.frequent_itemsets)} frequent itemsets")
        
        return self.frequent_itemsets
    
    def generate_rules(self, min_confidence):
        """
        Generate association rules from frequent itemsets.
        
        Args:
            min_confidence (float): Minimum confidence threshold
            
        Returns:
            DataFrame: Association rules with metrics
        """
        if self.frequent_itemsets is None or len(self.frequent_itemsets) == 0:
            print("No frequent itemsets found. Cannot generate rules.")
            return pd.DataFrame()
        
        print(f"\nGenerating association rules...")
        print(f"Minimum confidence: {min_confidence}")
        
        try:
            rules = association_rules(
                self.frequent_itemsets, 
                metric="confidence", 
                min_threshold=min_confidence
            )
            
            print(f"Generated {len(rules)} association rules")
            
            return rules
        except ValueError as e:
            print(f"No rules generated: {e}")
            return pd.DataFrame()
    
    def get_statistics(self):
        """
        Get statistics about the loaded data.
        
        Returns:
            dict: Dictionary containing statistics
        """
        stats = {
            'num_transactions': len(self.transactions),
            'num_unique_items': len(self.df_encoded.columns),
            'avg_transaction_size': sum(len(t) for t in self.transactions) / len(self.transactions) if self.transactions else 0
        }
        return stats


# Example usage and testing
if __name__ == "__main__":
    print("Testing Apriori and FP-Growth Algorithms")
    print("=" * 60)
    
    test_file = "generic_transactions.csv"
    
    try:
        # Test Apriori
        print("\n--- Testing Apriori ---")
        apriori_algo = AprioriAlgorithm(test_file)
        apriori_itemsets = apriori_algo.find_frequent_itemsets(0.3)
        apriori_rules = apriori_algo.generate_rules(0.6)
        
        print(f"\nApriori Results:")
        print(f"  Frequent Itemsets: {len(apriori_itemsets)}")
        print(f"  Rules: {len(apriori_rules)}")
        
        # Test FP-Growth
        print("\n--- Testing FP-Growth ---")
        fpgrowth_algo = FPGrowthAlgorithm(test_file)
        fpgrowth_itemsets = fpgrowth_algo.find_frequent_itemsets(0.3)
        fpgrowth_rules = fpgrowth_algo.generate_rules(0.6)
        
        print(f"\nFP-Growth Results:")
        print(f"  Frequent Itemsets: {len(fpgrowth_itemsets)}")
        print(f"  Rules: {len(fpgrowth_rules)}")
        
    except FileNotFoundError:
        print(f"\nError: {test_file} not found!")
        print("Please run data_generator.py first to create the datasets.")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()