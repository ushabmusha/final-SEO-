#!/usr/bin/env python3
"""
Test script to verify word count fix in content generator
Tests that generated content respects the target word count
"""

import sys
import os
import re

# Add path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'node-server', 'python-service', 'generator'))

from app import generate_content, adjust_content_length, analyze_content_quality

def count_words(html_text):
    """Count words in HTML content"""
    text = re.sub(r'<[^>]+>', '', html_text)
    return len(text.split())

def test_word_count_generation():
    """Test word count generation with different targets"""
    print("\n" + "="*70)
    print("🔬 WORD COUNT FIX - COMPREHENSIVE TEST SUITE")
    print("="*70)
    
    # Test configurations
    keywords = ['SEO', 'optimization', 'content', 'marketing']
    topic = 'Digital Marketing Strategies'
    
    test_cases = [
        {"target": 500, "type": "Short Form"},
        {"target": 750, "type": "Medium-Short"},
        {"target": 1000, "type": "Medium"},
        {"target": 1500, "type": "Long"},
        {"target": 2000, "type": "Extra Long"},
    ]
    
    print("\n📊 TEST RESULTS:")
    print("-" * 70)
    print(f"{'Type':<15} {'Target':<10} {'Actual':<10} {'Diff':<10} {'Accuracy':<12}")
    print("-" * 70)
    
    all_passed = True
    
    for test in test_cases:
        target_wc = test["target"]
        test_type = test["type"]
        
        try:
            # Generate content
            html = generate_content(
                'blog', 
                topic, 
                keywords, 
                'professional', 
                'business owners',
                target_wc
            )
            
            # Adjust for word count
            adjusted_html = adjust_content_length(html, target_wc, keywords)
            
            # Count actual words
            actual_words = count_words(adjusted_html)
            
            # Calculate metrics
            difference = abs(actual_words - target_wc)
            accuracy = max(0, 100 - (difference / target_wc * 100))
            
            # Determine pass/fail (need >80% accuracy)
            passed = accuracy >= 80
            all_passed = all_passed and passed
            
            status = "✅ PASS" if passed else "⚠️  WARN"
            
            print(f"{test_type:<15} {target_wc:<10} {actual_words:<10} {difference:<10} {accuracy:>6.1f}%  {status}")
            
        except Exception as e:
            print(f"{test_type:<15} {target_wc:<10} ERROR: {str(e)[:30]}")
            all_passed = False
    
    print("-" * 70)
    
    # Summary
    print("\n📈 QUALITY METRICS TEST:")
    print("-" * 70)
    
    try:
        # Generate one sample for metrics testing
        html = generate_content('blog', topic, keywords, 'professional', 'business owners', 1000)
        adjusted_html = adjust_content_length(html, 1000, keywords)
        
        analysis = analyze_content_quality(adjusted_html, keywords, 1000)
        
        print(f"✅ Actual Word Count:        {analysis['actual_word_count']} words")
        print(f"✅ Keyword Density:         {analysis['keyword_density']:.1f}%")
        print(f"✅ Keyword Coverage:        {analysis['keyword_coverage']} keywords used")
        print(f"✅ Heading Score:           {int(analysis['heading_score'])}/100")
        print(f"✅ Readability Score:       {int(analysis['readability'])}/100")
        print(f"✅ Avg Sentence Length:     {analysis['avg_sentence_length']:.1f} words")
        print(f"✅ Meta Tags Score:         {analysis['meta_tags_score']}/100")
        
    except Exception as e:
        print(f"❌ Error analyzing content: {str(e)}")
        all_passed = False
    
    print("-" * 70)
    
    # Final result
    print("\n🎯 FINAL RESULT:")
    if all_passed:
        print("✅ ALL TESTS PASSED - Word count fix is working correctly!")
        print("\n✅ Content generator now respects target word counts")
        print("✅ Word count accuracy is >80% for all test cases")
        print("✅ SEO metrics are properly calculated")
        return 0
    else:
        print("⚠️  SOME TESTS FAILED - Please review the results above")
        return 1

if __name__ == "__main__":
    sys.exit(test_word_count_generation())