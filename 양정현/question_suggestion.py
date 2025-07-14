from konlpy.tag import Okt
from collections import Counter
from transformers import BertTokenizer, BertModel
import torch
from sklearn.metrics.pairwise import cosine_similarity

# 1. 분석할 글 입력
text = "오늘은 팀에서 프로젝트 기획을 진행했다. 아이디어는 '일기장 프로젝트', '육아일기 프로젝트', 'ai면접관' 프로젝트였다. 모두가 괜찮은 주제였지만 각각의 프로젝트가 ssafy에서는 이미 흔한 주제였다. 따라서 특색을 살리거나 기술적으로 돋보일 필요가 있었다. 그래서 그 방향으로 리서치 하고 있었는데"

# 2. 형태소 분석 및 키워드 추출
okt = Okt()
nouns = okt.nouns(text)
stopwords = ['것', '수', '나', '우리', '오늘', '이', '가', '은', '는', '도', '에', '와', '과', '한', '하다']
filtered_nouns = [word for word in nouns if word not in stopwords and len(word) > 1]
counter = Counter(filtered_nouns)
common_nouns = [word for word, _ in counter.most_common(5)]  # 상위 5개 키워드

# 3. 질문 템플릿
templates = [
    "{}는 어땠나요?",
    "{}에 대해 더 이야기해볼 수 있나요?",
    "{}를 하면서 느낀 점은?",
    "{}와 관련해 기억에 남는 순간이 있나요?",
    "{}에 대해 앞으로 바라는 점이 있나요?"
]

# 4. 질문 생성
questions = [templates[i].format(common_nouns[0]) for i in range(5)]

# 5. BERT 임베딩 함수
tokenizer = BertTokenizer.from_pretrained('klue/bert-base')
model = BertModel.from_pretrained('klue/bert-base')

def get_embedding(txt):
    inputs = tokenizer(txt, return_tensors='pt', truncation=True, max_length=64)
    with torch.no_grad():
        outputs = model(**inputs)
    return outputs.last_hidden_state.mean(dim=1).numpy()

# 6. 입력 글 및 질문 임베딩
text_emb = get_embedding(text)
question_embs = [get_embedding(q) for q in questions]

# 7. 코사인 유사도 계산 및 추천
sims = [cosine_similarity(text_emb, q_emb)[0][0] for q_emb in question_embs]
top_idx = sims.index(max(sims))
print("추천 질문:", questions[top_idx])
