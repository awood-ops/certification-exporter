# Requires: Python 3, playwright, pandas
# Install dependencies: pip install playwright pandas
# Then run: playwright install
# Usage: python get_certifications_playwright.py

import asyncio
from playwright.async_api import async_playwright
import pandas as pd
import os
from pathlib import Path


# List of transcript URLs
urls = [
    'https://learn.microsoft.com/en-us/users/randomuser-1234/transcript/abcd1234'
    # Add more links here as needed
]

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        all_data = []
        for url in urls:
            page = await browser.new_page()
            await page.goto(url)
            await page.wait_for_timeout(5000)

            # Extract the user's name (usually in a heading or profile section)
            user_name = None
            for sel in ['h1', 'h2', '.profile-header-title', '.user-profile-header-title']:
                el = await page.query_selector(sel)
                if el:
                    text = (await el.inner_text()).strip()
                    if text and not text.lower().startswith('transcript') and not text.lower().startswith('microsoft'):
                        user_name = text
                        break
            if not user_name:
                title = await page.title()
                user_name = title.split('-')[0].strip() if '-' in title else title.strip()

            print(f"Extracting certifications for: {user_name}")

            tables = await page.query_selector_all('table')
            target_table = None
            for t in tables:
                header_row = await t.query_selector('tr')
                if not header_row:
                    continue
                header_text = ' '.join([(await th.inner_text()).strip() for th in await header_row.query_selector_all('th')])
                if header_text.startswith('Certification title Certification number Earned on'):
                    target_table = t
                    break

            if not target_table:
                print(f'Could not find the Active certifications table for {user_name} ({url})')
                await page.close()
                continue

            rows = await target_table.query_selector_all('tr')
            for row in rows[1:]:
                cols = await row.query_selector_all('td')
                col_texts = [await col.inner_text() for col in cols]
                if len(col_texts) == 4:
                    all_data.append([user_name] + [c.strip() for c in col_texts])
            await page.close()

        await browser.close()

        # Write all data to a single CSV with name column
        if all_data:
            headers = ['Name', 'Certification title', 'Certification number', 'Earned on', 'Expires on']
            df = pd.DataFrame(all_data, columns=headers)
            
            # Create output directory if it doesn't exist
            output_dir = Path('./output/certifications-output')
            output_dir.mkdir(parents=True, exist_ok=True)
            
            output_file = output_dir / 'active-certifications.csv'
            df.to_csv(output_file, index=False)
            print(f'Exported all active certifications to {output_file}')
        else:
            print('No certification data found.')

if __name__ == '__main__':
    asyncio.run(main())
