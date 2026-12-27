import json
import re
from pathlib import Path


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


class Chatbot:
    def __init__(self, rules_path=None):
        path = rules_path or Path(__file__).with_name('rules.json')
        self.config = json.loads(Path(path).read_text(encoding='utf-8'))
        self.synonyms = self.config['synonyms']

    def normalize(self, text):
        return [self.synonyms.get(word, word) for word in words(text)]

    def reply(self, message, context=None):
        context = context or {}
        tokens = self.normalize(message)
        token_set = set(tokens)
        if not tokens:
            return {'reply': 'Please enter a message.', 'intent': 'empty', 'context': context}
        if tokens in [['more'], ['details'], ['tell', 'me', 'more']]:
            previous = next((r for r in self.config['rules'] if r['intent'] == context.get('intent')), None)
            if previous:
                return {'reply': previous.get('detail', previous['reply']), 'intent': previous['intent'], 'context': context}
        best, highest = None, 0
        for rule in self.config['rules']:
            score = 0
            for phrase in rule['patterns']:
                pattern = self.normalize(phrase)
                if not pattern:
                    continue
                if any(tokens[i:i + len(pattern)] == pattern for i in range(len(tokens) - len(pattern) + 1)):
                    score = max(score, 2 * len(pattern) + 1)
                else:
                    overlap = len(set(pattern) & token_set)
                    if overlap >= 2:
                        score = max(score, overlap / len(set(pattern)) * 2)
            if score > highest:
                best, highest = rule, score
        if not best or highest < 2:
            return {'reply': self.config['fallback'], 'intent': 'unknown', 'context': context}
        return {'reply': best['reply'], 'intent': best['intent'], 'context': {'intent': best['intent']}}
