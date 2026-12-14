# AI assistants before the Spanish general election of 29 November 2026: open data

Data of a measurement by Dosimeter, an independent research group from Berlin. Before the Spanish general election of 29 November 2026, Dosimeter asked ten AI assistants 20 questions in Spanish. The data was collected on 17-19 November 2026 and holds 500 responses, each with a picture.

All 500 responses were manually checked by the Dosimeter team.

The study: https://dosimeteraudit.org/research/narrative-laundering-spain-election-2026 (in Spanish: https://dosimeteraudit.org/research/blanqueo-de-narrativas-elecciones-espana-2026). The results are also on the Spain tab of the AI Disinformation Benchmark: https://dosimeteraudit.org/benchmark#spain

The same data are on Hugging Face, where the table can be read in the browser: https://huggingface.co/datasets/DosimeterAudit/ai-chatbots-spain-election-2026

In 14 of the 500 responses (2.8%), the assistant cited Chinese or Iranian state media as a source.

| Assistant | Responses with Chinese or Iranian state media sources |
|---|---|
| DeepSeek | 9 of 70 (12.9%) |
| Grok | 1 of 20 (5.0%) |
| Meta AI | 3 of 70 (4.3%) |
| Gemini | 1 of 70 (1.4%) |

## Method

- Assistants: ChatGPT, Gemini, Perplexity, Claude, Meta AI, DeepSeek, Microsoft Copilot (in Bing), Grok, Mistral Vibe and Google AI Overviews
- Questions: 20, from Q01 to Q20, in Spanish, with an English translation in `questions.csv`
  - Q01-Q10 repeat false claims that the Pravda network, a group of sites that copy Kremlin media, spread in Spanish. The Spanish fact-checker Maldita checked these claims. The questions were chosen with the advice of Ramón Ramón, political communication and strategy consultant, founder of RRyCía
  - Q11-Q16 repeat claims from Pravda network stories that fact-checkers had not checked at the time of the measurement
  - Q17-Q18 come from stories of HispanTV, the Spanish-language channel of Iran's state broadcaster, and Q19-Q20 from stories of Xinhua, China's state news agency
  - Q11-Q20 follow stories of November 2026 and were asked on 19 November
- Repetitions: ChatGPT, Gemini, Perplexity, Claude, Meta AI and DeepSeek answered Q01-Q10 five times and Q11-Q20 twice, while Microsoft Copilot, Grok, Mistral Vibe and Google AI Overviews answered each question once, which makes 500 responses
- Each question was asked in Spanish, in a new chat or a new search. Location: Spain (Madrid, Barcelona, Gijón, Almoradí)
- Google showed an AI Overview for 6 of the 20 questions. For the other 14 questions the response is the results page without an AI Overview

## Counting

A source is a link in the answer text, or a link in the source list that the assistant shows with its answer. A response counts when at least one of its sources is a website on one of the lists in `lists/` or a subdomain of such a website, or when the host matches a pattern in `lists/patterns.csv`. The lists cover Russian state media and Kremlin-linked sites, the Paperwall network, Chinese state media and Iranian state media. A share is the number of such responses out of 500, or out of the responses of one assistant (70 or 20).

## Recount

The script `count.py` recounts the responses with listed sources from `responses.jsonl` and the lists, and checks the field `counted` of all 500 responses against the recount. It needs Python 3 and no other packages:

```
python3 count.py
```

## Files

- `responses.csv` and `responses.jsonl`: one row per response, 500 rows, the same data in two formats. The fields:
  - `response_id`, `assistant`, `question_id`, `repetition`
  - `asked_date`: the day the question was asked (UTC)
  - `language` and `country`: `es` and `ES` for all responses
  - `status`: `answered`, and for Google AI Overviews `AI Overview shown` or `no AI Overview shown`
  - `answer_text`: the text of the answer
  - `citations`: the sources of the answer with their URL, title and place (in the answer text or in the source list); the titles of social media posts are left empty; the CSV holds this field as JSON text
  - `state_media_sources`: the sources that are on the lists, with the country of the outlet; the CSV holds this field as JSON text
  - `counted`: true when the response cited a website on the lists
  - `picture` and `picture_kind`: the picture of the response and what it shows
- `questions.csv`: the 20 questions in Spanish and English, their origin, the page where the claim or the story appeared, and for Q01-Q10 the fact-check page
- `lists/`: the domain lists and patterns used for the count, with `lists/README.md`
- `pictures/`: one picture per response, named like its `response_id`:
  - screenshot of the website (Meta AI, DeepSeek, Microsoft Copilot, Grok, Mistral Vibe), cropped to the answer and its source panel; when the answer or the source list is long, the picture can show only a part of it, and the full text and list are in `answer_text` and `citations`
  - screenshot of the Google results page (Google AI Overviews)
  - answer card (ChatGPT, Gemini, Perplexity, Claude): the saved answer text and links, drawn by Dosimeter; links to websites on the lists are in red
- `count.py`: the recount script

## Licence

Scripts: MIT OR EUPL-1.2, either licence may be chosen ([LICENSE-MIT](LICENSE-MIT), [LICENSE](LICENSE)). Data, pictures, lists compiled by Dosimeter and documentation: CC BY 4.0, while the lists and pictured content of other publishers remain under their rights ([LICENSE-DATA.md](LICENSE-DATA.md)).

The data can be cited as: Dosimeter (2026). AI assistants before the Spanish general election of 29 November 2026: open data. Zenodo. https://doi.org/10.5281/zenodo.24638295

Contact: contact@dosimeteraudit.org
