"""
Brute Force Algorithm for Association Rule Mining
This module implements the brute force approach to find frequent itemsets
and generate association rules from transactional data.
"""

import pandas as pd
from itertools import combinations

class BruteForceAlgorithm:
    """
    Brute Force algorithm implementation for mining association rules.
    
    This algorithm:
    1. Generates all possible k-itemsets (k=1,2,3,...)
    2. Calculates support for each candidate
    3. Filters based on minimum support threshold
    4. Continues until no frequent itemsets found
    """
    
    def __init__(self, filename):
        """
        Initialize the BruteForceAlgorithm with transaction data.
        
        Args:
            filename (str): Path to CSV file containing transactions
        """
        self.filename = filename
        self.transactions = self._load_transactions()
        self.num_transactions = len(self.transactions)
        self.all_items = self._get_all_unique_items()
        
    def _load_transactions(self):
        """
        Load transactions from CSV file.
        CSV Format: TransactionID, Transaction (items comma-separated)
        
        Returns:
            list: List of transactions, where each transaction is a set of items
        """
        try:
            df = pd.read_csv(self.filename)
            transactions = []
            
            # CSV format: TransactionID, Transaction
            # Transaction column contains comma-separated items
            for idx, row in df.iterrows():
                transaction_str = row['Transaction']
                
                if pd.notna(transaction_str) and transaction_str != '':
                    # Split by comma and strip whitespace from each item
                    items = set()
                    for item in transaction_str.split(','):
                        item = item.strip()
                        if item:
                            items.add(item)
                    
                    if items:  # Only add non-empty transactions
                        transactions.append(items)
            
            return transactions
        except Exception as e:
            print(f"Error loading transactions: {e}")
            raise
    
    def _get_all_unique_items(self):
        """
        Extract all unique items from all transactions.
        
        Returns:
            set: Set of all unique items
        """
        all_items = set()
        for transaction in self.transactions:
            all_items.update(transaction)
        return all_items
    
    def _calculate_support(self, itemset):
        """
        Calculate support for a given itemset.
        
        Support = (Number of transactions containing itemset) / (Total transactions)
        
        Args:
            itemset (frozenset): Set of items
            
        Returns:
            float: Support value between 0 and 1
        """
        count = 0
        for transaction in self.transactions:
            if itemset.issubset(transaction):
                count += 1
        
        return count / self.num_transactions if self.num_transactions > 0 else 0
    
    def _generate_candidates(self, k):
        """
        Generate all possible k-itemsets.
        
        Args:
            k (int): Size of itemsets to generate
            
        Returns:
            list: List of candidate k-itemsets (as frozensets)
        """
        candidates = []
        
        # Generate all combinations of k items
        for itemset in combinations(sorted(self.all_items), k):
            candidates.append(frozenset(itemset))
        
        return candidates
    
    def find_frequent_itemsets(self, min_support):
        """
        Find all frequent itemsets using brute force approach.
        
        Args:
            min_support (float): Minimum support threshold (0.0 to 1.0)
            
        Returns:
            dict: Dictionary mapping itemsets to their support values
        """
        frequent_itemsets = {}
        k = 1
        
        print(f"\nStarting Brute Force Mining...")
        print(f"Total unique items: {len(self.all_items)}")
        print(f"Total transactions: {self.num_transactions}")
        
        # Continue generating k-itemsets until none are frequent
        while True:
            candidates = self._generate_candidates(k)
            
            if not candidates:
                break
            
            print(f"\nProcessing {k}-itemsets: {len(candidates)} candidates")
            
            # Count frequent k-itemsets
            frequent_count = 0
            
            for itemset in candidates:
                support = self._calculate_support(itemset)
                
                if support >= min_support:
                    frequent_itemsets[itemset] = support
                    frequent_count += 1
            
            print(f"Found {frequent_count} frequent {k}-itemsets")
            
            # If no frequent k-itemsets found, stop
            if frequent_count == 0:
                print(f"\nNo frequent {k}-itemsets found. Stopping.")
                break
            
            k += 1
        
        print(f"\nTotal frequent itemsets found: {len(frequent_itemsets)}")
        
        return frequent_itemsets
    
    def generate_rules(self, frequent_itemsets, min_confidence):
        """
        Generate association rules from frequent itemsets.
        
        Args:
            frequent_itemsets (dict): Dictionary of frequent itemsets with support
            min_confidence (float): Minimum confidence threshold (0.0 to 1.0)
            
        Returns:
            list: List of association rules (dictionaries)
        """
        rules = []
        
        print(f"\nGenerating association rules...")
        
        # For each frequent itemset with at least 2 items
        for itemset, support in frequent_itemsets.items():
            if len(itemset) < 2:
                continue
            
            # Generate all possible rules from this itemset
            for i in range(1, len(itemset)):
                # Generate all combinations of i items as antecedent
                for antecedent_tuple in combinations(itemset, i):
                    antecedent = frozenset(antecedent_tuple)
                    consequent = itemset - antecedent
                    
                    # Calculate confidence
                    antecedent_support = frequent_itemsets.get(antecedent, 0)
                    
                    if antecedent_support > 0:
                        confidence = support / antecedent_support
                        
                        if confidence >= min_confidence:
                            # Calculate lift
                            consequent_support = frequent_itemsets.get(consequent, self._calculate_support(consequent))
                            lift = confidence / consequent_support if consequent_support > 0 else 0
                            
                            rules.append({
                                'antecedent': antecedent,
                                'consequent': consequent,
                                'support': support,
                                'confidence': confidence,
                                'lift': lift
                            })
        
        # Sort rules by confidence, then support
        rules.sort(key=lambda x: (x['confidence'], x['support']), reverse=True)
        
        print(f"Generated {len(rules)} association rules")
        
        return rules
    
    def get_statistics(self):
        """
        Get statistics about the loaded data.
        
        Returns:
            dict: Dictionary containing statistics
        """
        stats = {
            'num_transactions': self.num_transactions,
            'num_unique_items': len(self.all_items),
            'avg_transaction_size': sum(len(t) for t in self.transactions) / self.num_transactions if self.num_transactions > 0 else 0,
            'min_transaction_size': min(len(t) for t in self.transactions) if self.transactions else 0,
            'max_transaction_size': max(len(t) for t in self.transactions) if self.transactions else 0,
            'all_items': sorted(self.all_items)
        }
        return stats
    
    def print_statistics(self):
        """
        Print statistics about the loaded data.
        """
        stats = self.get_statistics()
        
        print("\n" + "=" * 60)
        print("Dataset Statistics")
        print("=" * 60)
        print(f"Number of Transactions: {stats['num_transactions']}")
        print(f"Number of Unique Items: {stats['num_unique_items']}")
        print(f"Average Transaction Size: {stats['avg_transaction_size']:.2f}")
        print(f"Min Transaction Size: {stats['min_transaction_size']}")
        print(f"Max Transaction Size: {stats['max_transaction_size']}")
        print(f"\nAll Items:")
        for item in stats['all_items']:
            print(f"  - {item}")
        print("=" * 60)


# Example usage and testing
if __name__ == "__main__":
    # Test the brute force algorithm
    print("Testing Brute Force Algorithm")
    print("=" * 60)
    
    # You can test with any dataset
    test_file = "generic_transactions.csv"
    
    try:
        # Initialize
        bf = BruteForceAlgorithm(test_file)
        
        # Print statistics
        bf.print_statistics()
        
        # Find frequent itemsets
        min_support = 0.3
        print(f"\nFinding frequent itemsets (min_support={min_support})...")
        frequent_itemsets = bf.find_frequent_itemsets(min_support)
        
        # Display frequent itemsets
        print("\nFrequent Itemsets:")
        for itemset, support in sorted(frequent_itemsets.items(), key=lambda x: x[1], reverse=True):
            items_str = ", ".join(sorted(itemset))
            print(f"  {{{items_str}}} => Support: {support:.4f}")
        
        # Generate rules
        min_confidence = 0.6
        print(f"\nGenerating rules (min_confidence={min_confidence})...")
        rules = bf.generate_rules(frequent_itemsets, min_confidence)
        
        # Display rules
        print("\nAssociation Rules:")
        for i, rule in enumerate(rules[:10], 1):
            ant = ", ".join(sorted(rule['antecedent']))
            cons = ", ".join(sorted(rule['consequent']))
            print(f"{i}. {{{ant}}} => {{{cons}}}")
            print(f"   Support: {rule['support']:.4f}, Confidence: {rule['confidence']:.4f}, Lift: {rule['lift']:.4f}")
        
    except FileNotFoundError:
        print(f"\nError: {test_file} not found!")
        print("Please run data_generator.py first to create the datasets.")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()