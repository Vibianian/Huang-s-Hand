#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
学术论文风格分析脚本
用于从PDF论文中提取写作风格特征
"""

import os
import re
from collections import Counter

def extract_text_from_pdf(pdf_path):
    """从PDF提取文本"""
    try:
        from pypdf import PdfReader
        reader = PdfReader(pdf_path)
        text = ''
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + '\n'
        return text
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""

def analyze_writing_style(text):
    """分析写作风格"""
    results = {}

    # 1. 被动语态
    passive_patterns = re.findall(r'\b(is|are|was|were|be|been|being)\s+\w+ed\b', text, re.I)
    results['passive_voice'] = len(passive_patterns)

    # 2. 常用研究动词
    research_verbs = {
        'demonstrate': 0, 'show': 0, 'reveal': 0, 'indicate': 0, 'suggest': 0,
        'exhibit': 0, 'perform': 0, 'investigate': 0, 'observe': 0,
        'develop': 0, 'construct': 0, 'achieve': 0, 'report': 0, 'find': 0
    }
    for verb in research_verbs:
        research_verbs[verb] = len(re.findall(r'\b' + verb + r'\b', text, re.I))
    results['research_verbs'] = research_verbs

    # 3. 过渡词
    transition_words = {
        'however': 0, 'furthermore': 0, 'moreover': 0, 'additionally': 0,
        'consequently': 0, 'therefore': 0, 'thus': 0, 'nevertheless': 0,
        'although': 0, 'whereas': 0, 'meanwhile': 0, 'simultaneously': 0
    }
    for word in transition_words:
        transition_words[word] = len(re.findall(r'\b' + word + r'\b', text, re.I))
    results['transition_words'] = transition_words

    # 4. 常见句式
    patterns = {
        'here_we': len(re.findall(r'\bHere, we\b', text, re.I)),
        'our_findings': len(re.findall(r'\bOur findings\b', text, re.I)),
        'these_results': len(re.findall(r'\bThese results\b', text, re.I)),
        'with_the': len(re.findall(r'\bwith the\b', text, re.I)),
        'due_to': len(re.findall(r'\bdue to\b', text, re.I)),
    }
    results['patterns'] = patterns

    # 5. 提取前50个高频词（排除停用词）
    words = re.findall(r'\b[a-z]{4,}\b', text.lower())
    stop_words = {'this', 'that', 'with', 'from', 'have', 'been', 'were', 'they',
                  'which', 'their', 'also', 'such', 'these', 'those', 'will', 'more'}
    filtered_words = [w for w in words if w not in stop_words]
    results['top_words'] = Counter(filtered_words).most_common(50)

    return results

def analyze_folder(folder_path):
    """分析文件夹中的所有PDF"""
    files = sorted([f for f in os.listdir(folder_path) if f.endswith('.pdf')])

    all_text = ''
    for f in files:
        print(f"Analyzing: {f}")
        pdf_path = os.path.join(folder_path, f)
        text = extract_text_from_pdf(pdf_path)
        if text:
            all_text += text + '\n'

    if all_text:
        print(f"\nTotal text: {len(all_text)} characters")
        return analyze_writing_style(all_text)
    return None

def print_results(results):
    """打印分析结果"""
    print("\n" + "="*60)
    print("写作风格分析结果")
    print("="*60)

    print(f"\n被动语态使用次数: {results['passive_voice']}")

    print("\n高频研究动词:")
    sorted_verbs = sorted(results['research_verbs'].items(), key=lambda x: x[1], reverse=True)
    for verb, count in sorted_verbs[:10]:
        if count > 0:
            print(f"  {verb}: {count}")

    print("\n过渡词使用:")
    sorted_transitions = sorted(results['transition_words'].items(), key=lambda x: x[1], reverse=True)
    for word, count in sorted_transitions:
        if count > 0:
            print(f"  {word}: {count}")

    print("\n常见句式:")
    for pattern, count in results['patterns'].items():
        print(f"  {pattern}: {count}")

    print("\n高频实词 (Top 20):")
    for word, count in results['top_words'][:20]:
        print(f"  {word}: {count}")

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        folder = sys.argv[1]
    else:
        folder = "reference_papers"

    results = analyze_folder(folder)
    if results:
        print_results(results)
