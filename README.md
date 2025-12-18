# Dexibuprofen Dosing Calculator

간단한 파이썬 스크립트로 덱시부프로펜 시럽/정제 용량을 나이와 체중에 맞춰 계산합니다. 모든 계산 결과는 의료진 확인 없이 사용하지 마세요.

## 사용법
```bash
python dexibuprofen_calculator.py --help
python dexibuprofen_calculator.py syrup --age 4 --weight 18 --syrup-strength 60
python dexibuprofen_calculator.py tablet --age 25 --tablet-strength 300
```

## 기본 가정
- 소아(18세 미만): 6~8시간마다 체중 1kg당 5~10mg, 하루 최대 30mg/kg.
- 성인(18세 이상): 6~8시간마다 400mg, 하루 최대 1200mg.
- 시럽 기본 농도: 60mg/5mL (변경 가능).
- 정제 기본 함량: 200mg/정 (변경 가능).

⚠️ 이 도구는 교육용 참고용이며, 실제 처방은 반드시 의료진과 지역 가이드라인에 따르십시오.
