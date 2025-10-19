"""
Data Mining - Association Rule Mining Project
Main execution script that orchestrates the entire project workflow
Author: [Your Name]
Course: CS634 - Data Mining
"""

import os
import sys
import time
from brute_force import BruteForceAlgorithm
from apriori_fpgrowth import AprioriAlgorithm, FPGrowthAlgorithm

def display_header():
    """Display project header"""
    print("=" * 80)
    print(" " * 20 + "ASSOCIATION RULE MINING PROJECT")
    print("=" * 80)
    print()

def get_available_datasets():
    """Return dictionary of available datasets"""
    datasets = {
        '1': {'name': 'Amazon', 'file': 'amazon_transactions.csv'},
        '2': {'name': 'BestBuy', 'file': 'bestbuy_transactions.csv'},
        '3': {'name': 'Walmart', 'file': 'walmart_transactions.csv'},
        '4': {'name': 'Nike', 'file': 'nike_transactions.csv'},
        '5': {'name': 'Generic', 'file': 'generic_transactions.csv'}
    }
    return datasets

def display_datasets(datasets):
    """Display available datasets to user"""
    print("\nAvailable Datasets:")
    print("-" * 40)
    for key, value in datasets.items():
        print(f"{key}. {value['name']}")
    print("-" * 40)

def get_user_dataset_choice(datasets):
    """Prompt user to select a dataset with validation"""
    while True:
        try:
            choice = input("\nEnter dataset number (1-5): ").strip()
            
            if choice not in datasets:
                print("Invalid choice. Please enter a number between 1 and 5.")
                continue
            
            return datasets[choice]
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}. Please try again.")

def get_user_support():
    """Prompt user for minimum support with validation"""
    while True:
        try:
            support = input("\nEnter minimum support (0.0 to 1.0, e.g., 0.3): ").strip()
            support = float(support)
            
            if not (0.0 <= support <= 1.0):
                print("Support must be between 0.0 and 1.0. Please try again.")
                continue
            
            return support
        except ValueError:
            print("Invalid input. Please enter a decimal number (e.g., 0.3).")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}. Please try again.")

def get_user_confidence():
    """Prompt user for minimum confidence with validation"""
    while True:
        try:
            confidence = input("Enter minimum confidence (0.0 to 1.0, e.g., 0.6): ").strip()
            confidence = float(confidence)
            
            if not (0.0 <= confidence <= 1.0):
                print("Confidence must be between 0.0 and 1.0. Please try again.")
                continue
            
            return confidence
        except ValueError:
            print("Invalid input. Please enter a decimal number (e.g., 0.6).")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}. Please try again.")

def check_file_exists(filename):
    """Check if the dataset file exists"""
    if not os.path.exists(filename):
        print(f"\nError: Dataset file '{filename}' not found!")
        print("Please ensure all CSV files are in the same directory as this script.")
        print("\nRun this command to generate datasets:")
        print("  python data_generator.py")
        sys.exit(1)

def print_section_header(title):
    """Print a formatted section header"""
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80)

def run_brute_force(filename, min_support, min_confidence):
    """Run brute force algorithm"""
    print_section_header("BRUTE FORCE ALGORITHM")
    
    bf = BruteForceAlgorithm(filename)
    
    start_time = time.time()
    frequent_itemsets = bf.find_frequent_itemsets(min_support)
    rules = bf.generate_rules(frequent_itemsets, min_confidence)
    end_time = time.time()
    
    execution_time = end_time - start_time
    
    # Display results
    print(f"\n{'Frequent Itemsets Found:':<30} {len(frequent_itemsets)}")
    print(f"{'Association Rules Generated:':<30} {len(rules)}")
    print(f"{'Execution Time:':<30} {execution_time:.4f} seconds")
    
    # Display frequent itemsets
    if frequent_itemsets:
        print("\n--- Frequent Itemsets (Top 20) ---")
        for itemset, support in sorted(frequent_itemsets.items(), key=lambda x: (-len(x[0]), -x[1]))[:20]:
            items_str = ", ".join(sorted(itemset))
            print(f"  {{{items_str}}} => Support: {support:.4f}")
        if len(frequent_itemsets) > 20:
            print(f"  ... and {len(frequent_itemsets) - 20} more itemsets")
    
    # Display association rules
    if rules:
        print("\n--- Association Rules (Top 20) ---")
        for i, rule in enumerate(rules[:20], 1):
            antecedent = ", ".join(sorted(rule['antecedent']))
            consequent = ", ".join(sorted(rule['consequent']))
            print(f"  {i}. {{{antecedent}}} => {{{consequent}}}")
            print(f"     Support: {rule['support']:.4f}, Confidence: {rule['confidence']:.4f}")
        if len(rules) > 20:
            print(f"  ... and {len(rules) - 20} more rules")
    
    return execution_time, len(frequent_itemsets), len(rules)

def run_apriori(filename, min_support, min_confidence):
    """Run Apriori algorithm"""
    print_section_header("APRIORI ALGORITHM")
    
    apriori = AprioriAlgorithm(filename)
    
    start_time = time.time()
    frequent_itemsets = apriori.find_frequent_itemsets(min_support)
    rules = apriori.generate_rules(min_confidence)
    end_time = time.time()
    
    execution_time = end_time - start_time
    
    # Display results
    print(f"\n{'Frequent Itemsets Found:':<30} {len(frequent_itemsets)}")
    print(f"{'Association Rules Generated:':<30} {len(rules)}")
    print(f"{'Execution Time:':<30} {execution_time:.4f} seconds")
    
    # Display frequent itemsets
    if not frequent_itemsets.empty:
        print("\n--- Frequent Itemsets (Top 20) ---")
        for idx, row in frequent_itemsets.head(20).iterrows():
            items_str = ", ".join(sorted(row['itemsets']))
            print(f"  {{{items_str}}} => Support: {row['support']:.4f}")
        if len(frequent_itemsets) > 20:
            print(f"  ... and {len(frequent_itemsets) - 20} more itemsets")
    
    # Display association rules
    if not rules.empty:
        print("\n--- Association Rules (Top 20) ---")
        for i, (idx, rule) in enumerate(rules.head(20).iterrows(), 1):
            antecedent = ", ".join(sorted(rule['antecedents']))
            consequent = ", ".join(sorted(rule['consequents']))
            print(f"  {i}. {{{antecedent}}} => {{{consequent}}}")
            print(f"     Support: {rule['support']:.4f}, Confidence: {rule['confidence']:.4f}")
        if len(rules) > 20:
            print(f"  ... and {len(rules) - 20} more rules")
    
    return execution_time, len(frequent_itemsets), len(rules)

def run_fpgrowth(filename, min_support, min_confidence):
    """Run FP-Growth algorithm"""
    print_section_header("FP-GROWTH ALGORITHM")
    
    fpg = FPGrowthAlgorithm(filename)
    
    start_time = time.time()
    frequent_itemsets = fpg.find_frequent_itemsets(min_support)
    rules = fpg.generate_rules(min_confidence)
    end_time = time.time()
    
    execution_time = end_time - start_time
    
    # Display results
    print(f"\n{'Frequent Itemsets Found:':<30} {len(frequent_itemsets)}")
    print(f"{'Association Rules Generated:':<30} {len(rules)}")
    print(f"{'Execution Time:':<30} {execution_time:.4f} seconds")
    
    # Display frequent itemsets
    if not frequent_itemsets.empty:
        print("\n--- Frequent Itemsets (Top 20) ---")
        for idx, row in frequent_itemsets.head(20).iterrows():
            items_str = ", ".join(sorted(row['itemsets']))
            print(f"  {{{items_str}}} => Support: {row['support']:.4f}")
        if len(frequent_itemsets) > 20:
            print(f"  ... and {len(frequent_itemsets) - 20} more itemsets")
    
    # Display association rules
    if not rules.empty:
        print("\n--- Association Rules (Top 20) ---")
        for i, (idx, rule) in enumerate(rules.head(20).iterrows(), 1):
            antecedent = ", ".join(sorted(rule['antecedents']))
            consequent = ", ".join(sorted(rule['consequents']))
            print(f"  {i}. {{{antecedent}}} => {{{consequent}}}")
            print(f"     Support: {rule['support']:.4f}, Confidence: {rule['confidence']:.4f}")
        if len(rules) > 20:
            print(f"  ... and {len(rules) - 20} more rules")
    
    return execution_time, len(frequent_itemsets), len(rules)

def display_comparison(bf_time, ap_time, fp_time):
    """Display performance comparison"""
    print_section_header("PERFORMANCE COMPARISON")
    
    print(f"\n{'Algorithm':<20} {'Execution Time':<20} {'Speed Rank'}")
    print("-" * 60)
    
    times = [
        ('Brute Force', bf_time),
        ('Apriori', ap_time),
        ('FP-Growth', fp_time)
    ]
    
    sorted_times = sorted(times, key=lambda x: x[1])
    
    for rank, (name, exec_time) in enumerate(sorted_times, 1):
        print(f"{name:<20} {exec_time:.4f} seconds{'':<7} #{rank}")
    
    print("\nAnalysis:")
    print(f"  - Fastest: {sorted_times[0][0]} ({sorted_times[0][1]:.4f}s)")
    print(f"  - Slowest: {sorted_times[-1][0]} ({sorted_times[-1][1]:.4f}s)")
    
    if sorted_times[-1][1] > 0:
        speedup = sorted_times[-1][1] / sorted_times[0][1]
        print(f"  - {sorted_times[0][0]} is {speedup:.2f}x faster than {sorted_times[-1][0]}")

def main():
    """Main execution function"""
    try:
        # Display header
        display_header()
        
        # Get available datasets
        datasets = get_available_datasets()
        
        # Display and get user choice
        display_datasets(datasets)
        selected_dataset = get_user_dataset_choice(datasets)
        
        print(f"\nSelected Dataset: {selected_dataset['name']}")
        
        # Check if file exists
        check_file_exists(selected_dataset['file'])
        
        # Get user parameters
        min_support = get_user_support()
        min_confidence = get_user_confidence()
        
        print(f"\nParameters:")
        print(f"  - Dataset: {selected_dataset['name']}")
        print(f"  - Minimum Support: {min_support}")
        print(f"  - Minimum Confidence: {min_confidence}")
        
        input("\nPress Enter to start mining...")
        
        # Run algorithms
        bf_time, bf_itemsets, bf_rules = run_brute_force(
            selected_dataset['file'], min_support, min_confidence
        )
        
        ap_time, ap_itemsets, ap_rules = run_apriori(
            selected_dataset['file'], min_support, min_confidence
        )
        
        fp_time, fp_itemsets, fp_rules = run_fpgrowth(
            selected_dataset['file'], min_support, min_confidence
        )
        
        # Display comparison
        display_comparison(bf_time, ap_time, fp_time)
        
        print("\n" + "=" * 80)
        print(" " * 25 + "MINING COMPLETE")
        print("=" * 80)
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()