#!/usr/bin/env python3
"""
YouTube Transcript Extractor & Content Analyzer
Extracts transcripts from YouTube videos and analyzes them for content planning
"""

import re
import json
import csv
from datetime import datetime
from typing import List, Dict, Optional
import time

try:
    from youtube_transcript_api import YouTubeTranscriptApi
    from youtube_transcript_api.formatters import TextFormatter
except ImportError:
    print("Installing required package: youtube-transcript-api")
    import subprocess
    subprocess.check_call(["pip", "install", "youtube-transcript-api"])
    from youtube_transcript_api import YouTubeTranscriptApi
    from youtube_transcript_api.formatters import TextFormatter


def extract_video_id(url: str) -> Optional[str]:
    """Extract video ID from YouTube URL"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
        r'youtube\.com\/watch\?.*v=([^&\n?#]+)'
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def get_transcript(video_id: str, max_retries: int = 3) -> Optional[Dict]:
    """Get transcript for a YouTube video with retry logic"""
    for attempt in range(max_retries):
        try:
            api = YouTubeTranscriptApi()
            transcript_list = api.fetch(video_id, languages=['en', 'ar'])
            formatter = TextFormatter()
            text = formatter.format_transcript(transcript_list)

            return {
                'video_id': video_id,
                'transcript': text,
                'language': 'en',
                'success': True,
                'error': None,
                'duration_from_transcript': len(transcript_list)
            }
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
                continue
            return {
                'video_id': video_id,
                'transcript': None,
                'success': False,
                'error': str(e)
            }

    return None


def process_videos(video_data: List[Dict]) -> List[Dict]:
    """Process all videos and extract transcripts"""
    results = []
    total = len(video_data)

    print(f"\n{'='*60}")
    print(f"Processing {total} videos...")
    print(f"{'='*60}\n")

    for idx, video in enumerate(video_data, 1):
        url = video.get('link', '')
        title = video.get('Title', 'Unknown')

        video_id = extract_video_id(url)

        if not video_id:
            print(f"[{idx}/{total}] ❌ Invalid URL: {title[:50]}")
            results.append({
                **video,
                'video_id': None,
                'transcript': None,
                'success': False,
                'error': 'Invalid URL'
            })
            continue

        print(f"[{idx}/{total}] Processing: {title[:60]}...")

        transcript_data = get_transcript(video_id)

        result = {
            **video,
            **transcript_data
        }

        if transcript_data['success']:
            print(f"           ✅ Success! ({len(transcript_data['transcript'])} chars)")
        else:
            print(f"           ❌ Failed: {transcript_data['error']}")

        results.append(result)

        # Rate limiting
        time.sleep(0.5)

    return results


def analyze_transcripts(results: List[Dict]) -> Dict:
    """Analyze all transcripts for themes and topics"""
    analysis = {
        'total_videos': len(results),
        'successful_extractions': sum(1 for r in results if r['success']),
        'failed_extractions': sum(1 for r in results if not r['success']),
        'total_transcript_length': 0,
        'topics': {},
        'tools_mentioned': {},
        'common_themes': []
    }

    # Keywords to track
    keywords = {
        'Clay': ['clay', 'clay.com', 'claygent'],
        'GTM': ['gtm', 'go to market', 'go-to-market'],
        'Smartlead': ['smartlead'],
        'HeyReach': ['heyreach'],
        'LinkedIn': ['linkedin', 'sales navigator'],
        'Cold Email': ['cold email', 'outreach', 'email campaign'],
        'Personalization': ['personalize', 'personalisation', 'personalized'],
        'Automation': ['automate', 'automation', 'workflow'],
        'Web Scraping': ['scrape', 'scraping', 'extract'],
        'Lead Generation': ['lead generation', 'lead gen', 'find leads'],
        'Enrichment': ['enrich', 'enrichment', 'data enrichment'],
        'Waterfall': ['waterfall', 'email waterfall'],
        'Recruitment': ['recruit', 'recruiter', 'hiring'],
        'AI': ['ai', 'artificial intelligence', 'chatgpt', 'openai']
    }

    for result in results:
        if result['success'] and result['transcript']:
            transcript_lower = result['transcript'].lower()
            analysis['total_transcript_length'] += len(result['transcript'])

            # Count keyword mentions
            for topic, terms in keywords.items():
                if topic not in analysis['topics']:
                    analysis['topics'][topic] = 0

                for term in terms:
                    analysis['topics'][topic] += transcript_lower.count(term)

    return analysis


def save_results(results: List[Dict], output_file: str = 'transcripts_output.json'):
    """Save results to JSON file"""
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n✅ Results saved to {output_file}")


def save_analysis(analysis: Dict, output_file: str = 'content_analysis.json'):
    """Save analysis to JSON file"""
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(analysis, f, indent=2, ensure_ascii=False)
    print(f"✅ Analysis saved to {output_file}")


def create_summary_report(results: List[Dict], analysis: Dict) -> str:
    """Create a summary report"""
    report = f"""
{'='*60}
YOUTUBE TRANSCRIPT EXTRACTION REPORT
{'='*60}

📊 STATISTICS:
   Total Videos: {analysis['total_videos']}
   ✅ Successful: {analysis['successful_extractions']}
   ❌ Failed: {analysis['failed_extractions']}
   Success Rate: {(analysis['successful_extractions']/analysis['total_videos']*100):.1f}%
   Total Content: {analysis['total_transcript_length']:,} characters

{'='*60}
📈 TOP TOPICS FOUND:
"""

    # Sort topics by frequency
    sorted_topics = sorted(analysis['topics'].items(), key=lambda x: x[1], reverse=True)

    for topic, count in sorted_topics[:15]:
        if count > 0:
            report += f"   {topic:.<30} {count:>5} mentions\n"

    report += f"\n{'='*60}\n"

    return report


def main():
    """Main execution function"""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║  YouTube Transcript Extractor & Content Analyzer        ║
    ║  For GTM Engineering & Clay Content Planning            ║
    ╚══════════════════════════════════════════════════════════╝
    """)

    # This will be populated from Google Sheets data
    # For now, we'll read from a CSV file
    print("📄 Looking for video data file...")

    # Check if CSV exists
    import os
    if os.path.exists('youtube_videos.csv'):
        print("✅ Found youtube_videos.csv")
        print("\nReading video data...")

        video_data = []
        with open('youtube_videos.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            video_data = list(reader)

        print(f"✅ Loaded {len(video_data)} videos")

        # Process videos
        results = process_videos(video_data)

        # Analyze transcripts
        print("\n📊 Analyzing transcripts...")
        analysis = analyze_transcripts(results)

        # Save results
        save_results(results, 'transcripts_output.json')
        save_analysis(analysis, 'content_analysis.json')

        # Create and display summary
        summary = create_summary_report(results, analysis)
        print(summary)

        # Save summary to file
        with open('extraction_summary.txt', 'w', encoding='utf-8') as f:
            f.write(summary)
        print("✅ Summary saved to extraction_summary.txt")

        print("\n✅ ALL DONE! Check the output files for detailed results.")

    else:
        print("❌ youtube_videos.csv not found!")
        print("\nPlease create a CSV file with columns: link, Duration, Title, Views, Uploaded from")
        print("Or run: python youtube_transcript_extractor.py with your data")


if __name__ == "__main__":
    main()
