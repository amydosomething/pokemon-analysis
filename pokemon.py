# Pokemon Dataset Analysis with Seaborn and Matplotlib
# Author: Your Name
# Date: September 15, 2025

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

# Set style for better looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Load the dataset
def load_data():
    """Load and prepare the Pokemon dataset"""
    try:
        df = pd.read_csv('Pokemon.csv')
        print(f"Dataset loaded successfully!")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        return df
    except FileNotFoundError:
        print("Error: Pokemon.csv file not found. Please make sure it's in the same directory.")
        return None

def basic_info(df):
    """Display basic information about the dataset"""
    print("\n" + "="*50)
    print("DATASET OVERVIEW")
    print("="*50)
    print(f"Total Pokemon: {len(df)}")
    print(f"Columns: {len(df.columns)}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nDataset Info:")
    print(df.info())
    
    print("\nBasic Statistics:")
    print(df.describe())
    
    print(f"\nLegendary Pokemon: {df['Legendary'].sum()}")
    print(f"Regular Pokemon: {len(df) - df['Legendary'].sum()}")
    
    return df

def create_visualizations(df):
    """Create various visualizations using Seaborn"""
    
    # Set up the plotting parameters
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 10
    
    # 1. Distribution of Pokemon by Generation (Bar Plot)
    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1)
    generation_counts = df['Generation'].value_counts().sort_index()
    sns.barplot(x=generation_counts.index, y=generation_counts.values, palette='viridis')
    plt.title('Distribution of Pokemon by Generation', fontsize=14, fontweight='bold')
    plt.xlabel('Generation')
    plt.ylabel('Number of Pokemon')
    
    # Add value labels on bars
    for i, v in enumerate(generation_counts.values):
        plt.text(i, v + 5, str(v), ha='center', va='bottom')
    
    # 2. Type 1 Distribution (Top 10)
    plt.subplot(1, 2, 2)
    type1_counts = df['Type 1'].value_counts().head(10)
    sns.barplot(y=type1_counts.index, x=type1_counts.values, palette='Set2')
    plt.title('Top 10 Primary Types Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Pokemon')
    plt.ylabel('Primary Type')
    
    # Add value labels
    for i, v in enumerate(type1_counts.values):
        plt.text(v + 1, i, str(v), ha='left', va='center')
    
    plt.tight_layout()
    plt.savefig('pokemon_distributions.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 3. Base Stats Distribution (Box Plots)
    plt.figure(figsize=(15, 10))
    stats_columns = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
    
    for i, stat in enumerate(stats_columns, 1):
        plt.subplot(2, 3, i)
        sns.boxplot(y=df[stat], palette=['lightblue'])
        plt.title(f'{stat} Distribution', fontsize=12, fontweight='bold')
        plt.ylabel(stat)
        
        # Add mean line
        mean_val = df[stat].mean()
        plt.axhline(mean_val, color='red', linestyle='--', alpha=0.7, 
                   label=f'Mean: {mean_val:.1f}')
        plt.legend()
    
    plt.suptitle('Pokemon Base Stats Distributions', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('base_stats_boxplots.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 4. Legendary vs Regular Pokemon Comparison (Violin Plots)
    plt.figure(figsize=(15, 10))
    
    for i, stat in enumerate(stats_columns, 1):
        plt.subplot(2, 3, i)
        sns.violinplot(data=df, x='Legendary', y=stat, palette=['lightcoral', 'gold'])
        plt.title(f'{stat}: Legendary vs Regular', fontsize=12, fontweight='bold')
        plt.xlabel('Legendary Status')
        plt.ylabel(stat)
    
    plt.suptitle('Legendary vs Regular Pokemon Stats Comparison', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('legendary_comparison_violin.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 5. Total Stats by Type (Top 10 Types)
    plt.figure(figsize=(14, 8))
    top_types = df['Type 1'].value_counts().head(10).index
    df_top_types = df[df['Type 1'].isin(top_types)]
    
    sns.boxplot(data=df_top_types, x='Type 1', y='Total', palette='Set3')
    plt.title('Total Stats Distribution by Primary Type (Top 10 Types)', 
              fontsize=14, fontweight='bold')
    plt.xlabel('Primary Type')
    plt.ylabel('Total Stats')
    plt.xticks(rotation=45)
    plt.savefig('total_stats_by_type.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 6. Correlation Heatmap of Base Stats
    plt.figure(figsize=(10, 8))
    correlation_matrix = df[stats_columns + ['Total']].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, fmt='.2f', cbar_kws={'shrink': 0.8})
    plt.title('Correlation Matrix of Pokemon Base Stats', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('stats_correlation_heatmap.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 7. Attack vs Defense Scatter Plot with Type coloring
    plt.figure(figsize=(12, 8))
    
    # Get top 6 types for better visualization
    top_6_types = df['Type 1'].value_counts().head(6).index
    df_scatter = df[df['Type 1'].isin(top_6_types)]
    
    sns.scatterplot(data=df_scatter, x='Attack', y='Defense', 
                   hue='Type 1', size='Total', sizes=(20, 200), alpha=0.7)
    plt.title('Attack vs Defense by Pokemon Type (Top 6 Types)', 
              fontsize=14, fontweight='bold')
    plt.xlabel('Attack')
    plt.ylabel('Defense')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.savefig('attack_vs_defense_scatter.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 8. Speed Distribution by Generation (KDE Plot)
    plt.figure(figsize=(12, 8))
    
    generations = sorted(df['Generation'].unique())
    for gen in generations:
        gen_data = df[df['Generation'] == gen]['Speed']
        sns.kdeplot(gen_data, label=f'Generation {gen}', alpha=0.7)
    
    plt.title('Speed Distribution by Generation (KDE)', fontsize=14, fontweight='bold')
    plt.xlabel('Speed')
    plt.ylabel('Density')
    plt.legend()
    plt.savefig('speed_distribution_kde.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 9. Swarm Plot: HP by Type (Top 8 Types)
    plt.figure(figsize=(14, 8))
    top_8_types = df['Type 1'].value_counts().head(8).index
    df_swarm = df[df['Type 1'].isin(top_8_types)]
    
    sns.swarmplot(data=df_swarm, x='Type 1', y='HP', alpha=0.7, size=4)
    plt.title('HP Distribution by Primary Type (Swarm Plot)', fontsize=14, fontweight='bold')
    plt.xlabel('Primary Type')
    plt.ylabel('HP')
    plt.xticks(rotation=45)
    plt.savefig('hp_swarm_plot.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 10. Dual-Type Pokemon Analysis (Stacked Bar Chart)
    plt.figure(figsize=(14, 8))
    
    # Create dual type combinations
    df['Dual_Type'] = df['Type 2'].notna()
    dual_type_by_gen = df.groupby(['Generation', 'Dual_Type']).size().unstack(fill_value=0)
    
    dual_type_by_gen.plot(kind='bar', stacked=True, color=['lightcoral', 'skyblue'])
    plt.title('Single vs Dual-Type Pokemon by Generation', fontsize=14, fontweight='bold')
    plt.xlabel('Generation')
    plt.ylabel('Number of Pokemon')
    plt.legend(['Single Type', 'Dual Type'])
    plt.xticks(rotation=0)
    plt.savefig('dual_type_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 11. Radar Chart for Average Stats by Type (Top 6 Types)
    from math import pi
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12), subplot_kw=dict(projection='polar'))
    axes = axes.flatten()
    
    top_6_types = df['Type 1'].value_counts().head(6).index
    stats_columns = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
    
    for i, pokemon_type in enumerate(top_6_types):
        ax = axes[i]
        type_data = df[df['Type 1'] == pokemon_type]
        
        # Calculate average stats
        avg_stats = [type_data[stat].mean() for stat in stats_columns]
        
        # Angles for each stat
        angles = [n / len(stats_columns) * 2 * pi for n in range(len(stats_columns))]
        angles += angles[:1]  # Complete the circle
        avg_stats += avg_stats[:1]  # Complete the circle
        
        ax.plot(angles, avg_stats, 'o-', linewidth=2, label=pokemon_type)
        ax.fill(angles, avg_stats, alpha=0.25)
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(stats_columns)
        ax.set_title(f'{pokemon_type} Type Average Stats', fontweight='bold')
        ax.grid(True)
        ax.set_ylim(0, 100)
    
    plt.suptitle('Pokemon Type Stat Profiles (Radar Charts)', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('radar_charts_by_type.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 12. Treemap-style Visualization (using rectangles)
    fig, ax = plt.subplots(figsize=(14, 10))
    
    # Get top 12 types for treemap
    type_counts = df['Type 1'].value_counts().head(12)
    
    # Create a simple treemap using rectangles
    import matplotlib.patches as patches
    
    # Calculate positions and sizes
    total = type_counts.sum()
    colors = plt.cm.Set3(np.linspace(0, 1, len(type_counts)))
    
    y_pos = 0
    for i, (type_name, count) in enumerate(type_counts.items()):
        height = count / total * 10
        width = 10
        
        rect = patches.Rectangle((0, y_pos), width, height, 
                               facecolor=colors[i], edgecolor='white', linewidth=2)
        ax.add_patch(rect)
        
        # Add text
        ax.text(width/2, y_pos + height/2, f'{type_name}\n{count}', 
                ha='center', va='center', fontweight='bold', fontsize=10)
        
        y_pos += height
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.set_title('Pokemon Type Distribution (Treemap Style)', fontsize=14, fontweight='bold')
    ax.axis('off')
    
    plt.savefig('treemap_types.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 13. Diverging Bar Chart (Stats vs Average)
    plt.figure(figsize=(12, 10))
    
    # Calculate stats relative to overall average
    stats_columns = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
    overall_avg = df[stats_columns].mean()
    
    # Get average stats for top 8 types
    top_8_types = df['Type 1'].value_counts().head(8).index
    type_averages = df[df['Type 1'].isin(top_8_types)].groupby('Type 1')[stats_columns].mean()
    
    # Calculate differences from overall average
    differences = type_averages.subtract(overall_avg, axis=1)
    
    # Create diverging bar chart
    fig, axes = plt.subplots(len(stats_columns), 1, figsize=(12, 16))
    
    for i, stat in enumerate(stats_columns):
        stat_diffs = differences[stat].sort_values()
        colors = ['red' if x < 0 else 'green' for x in stat_diffs.values]
        
        axes[i].barh(range(len(stat_diffs)), stat_diffs.values, color=colors, alpha=0.7)
        axes[i].set_yticks(range(len(stat_diffs)))
        axes[i].set_yticklabels(stat_diffs.index)
        axes[i].set_title(f'{stat} - Deviation from Average', fontweight='bold')
        axes[i].axvline(x=0, color='black', linestyle='-', alpha=0.3)
        axes[i].set_xlabel('Difference from Overall Average')
    
    plt.suptitle('Type Performance vs Overall Average (Diverging Bars)', 
                 fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('diverging_bars_type_performance.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 14. Donut Charts for Type Combinations
    fig, axes = plt.subplots(1, 2, figsize=(16, 8))
    
    # Single vs Dual type donut
    single_dual = df['Type 2'].isna().value_counts()
    single_dual.index = ['Dual Type', 'Single Type']
    
    # Create donut chart
    wedges, texts = axes[0].pie(single_dual.values, labels=single_dual.index, 
                               startangle=90, pctdistance=0.85)
    
    # Add a white circle in the center to create donut effect
    centre_circle = plt.Circle((0,0), 0.70, fc='white')
    axes[0].add_artist(centre_circle)
    axes[0].set_title('Single vs Dual Type Pokemon', fontsize=14, fontweight='bold')
    
    # Legendary distribution donut
    legendary_dist = df['Legendary'].value_counts()
    legendary_dist.index = ['Regular', 'Legendary']
    
    wedges2, texts2 = axes[1].pie(legendary_dist.values, labels=legendary_dist.index, 
                                 startangle=90, pctdistance=0.85, colors=['lightblue', 'gold'])
    
    centre_circle2 = plt.Circle((0,0), 0.70, fc='white')
    axes[1].add_artist(centre_circle2)
    axes[1].set_title('Legendary vs Regular Pokemon', fontsize=14, fontweight='bold')
    
    plt.savefig('donut_charts.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("All visualizations have been created and saved!")

def analyze_data(df):
    """Perform detailed analysis and provide insights"""
    
    print("\n" + "="*60)
    print("DATA ANALYSIS AND INSIGHTS")
    print("="*60)
    
    # 1. Generation Analysis
    print("\n1. GENERATION ANALYSIS:")
    gen_stats = df.groupby('Generation').agg({
        'Total': ['count', 'mean', 'max'],
        'Legendary': 'sum'
    }).round(2)
    print(gen_stats)
    
    # 2. Type Analysis
    print("\n2. PRIMARY TYPE ANALYSIS:")
    type_stats = df.groupby('Type 1').agg({
        'Total': ['count', 'mean'],
        'Attack': 'mean',
        'Defense': 'mean',
        'Speed': 'mean',
        'Legendary': 'sum'
    }).round(2).sort_values(('Total', 'mean'), ascending=False).head(10)
    print(type_stats)
    
    # 3. Legendary Analysis
    print("\n3. LEGENDARY POKEMON ANALYSIS:")
    legendary_stats = df.groupby('Legendary').agg({
        'Total': 'mean',
        'HP': 'mean',
        'Attack': 'mean',
        'Defense': 'mean',
        'Sp. Atk': 'mean',
        'Sp. Def': 'mean',
        'Speed': 'mean'
    }).round(2)
    print(legendary_stats)
    
    # 4. Top performers
    print("\n4. TOP PERFORMERS:")
    print(f"Strongest Pokemon (Total): {df.loc[df['Total'].idxmax(), 'Name']} - {df['Total'].max()}")
    print(f"Highest Attack: {df.loc[df['Attack'].idxmax(), 'Name']} - {df['Attack'].max()}")
    print(f"Highest Defense: {df.loc[df['Defense'].idxmax(), 'Name']} - {df['Defense'].max()}")
    print(f"Fastest Pokemon: {df.loc[df['Speed'].idxmax(), 'Name']} - {df['Speed'].max()}")
    print(f"Highest HP: {df.loc[df['HP'].idxmax(), 'Name']} - {df['HP'].max()}")
    
    # 5. Correlations
    print("\n5. STRONGEST CORRELATIONS:")
    stats_columns = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed', 'Total']
    corr_matrix = df[stats_columns].corr()
    
    # Get correlations with Total (excluding Total vs Total)
    total_corr = corr_matrix['Total'].drop('Total').sort_values(ascending=False)
    print("Correlations with Total Stats:")
    for stat, corr in total_corr.items():
        print(f"  {stat}: {corr:.3f}")

def main():
    """Main function to run the complete analysis"""
    print("Pokemon Dataset Analysis")
    print("=" * 50)
    
    # Load data
    df = load_data()
    if df is None:
        return
    
    # Basic information
    df = basic_info(df)
    
    # Create visualizations
    print("\nCreating visualizations...")
    create_visualizations(df)
    
    # Analyze data
    analyze_data(df)
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)
    print("Generated files:")
    print("- pokemon_distributions.png")
    print("- base_stats_boxplots.png") 
    print("- legendary_comparison_violin.png")
    print("- total_stats_by_type.png")
    print("- stats_correlation_heatmap.png")
    print("- attack_vs_defense_scatter.png")
    print("- speed_distribution_kde.png")
    print("- hp_swarm_plot.png")
    print("- dual_type_analysis.png")
    print("- radar_charts_by_type.png")
    print("- treemap_types.png")
    print("- diverging_bars_type_performance.png")
    print("- donut_charts.png")

if __name__ == "__main__":
    main()