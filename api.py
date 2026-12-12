import requests
import streamlit as st

API_URL = 'https://www.career.go.kr/cnet/openapi/getOpenApi'


def search_external_uns(keyword):
    if not keyword.strip():
        return []

    try:
        API_KEY = st.secrets["API_KEY"]
    except KeyError:
        st.error("API_KEY가 Streamlit Cloud Secrets에 등록되지 않았습니다.")
        return []

    params = {
        'apiKey': API_KEY,
        'svcType': 'api',
        'svcCode': 'SCHOOL',
        'contentType': 'json',
        'gubun': 'univ_list',
        'sch1': '100323',
        'sch2': '100328',
        'searchSchulNm': keyword.strip().replace(' ', ''),
        'thisPage': '1',
        'perPage': '10'
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        # 실제 API 요청 주소 확인
        st.write("API 요청 URL:")


        # HTTP 상태 코드 확인
        #st.write("HTTP 상태 코드:")
        #st.write(response.status_code)
        #st.write("응답 데이터의 최상위 키:")
        #st.write(list(data.keys()))

        school_data = data.get('dataSearch', {})

      
        #st.write("dataSearch 내부 키:")
        #st.write(list(school_data.keys()))
        #st.write("API 원본 응답:")
        #st.json(data)

 
        # API 원본 응답 확인
    #    st.write(
    #        "전체 검색 결과 수:",
    #        data.get('dataSearch', {}).get('totalCount')
    #    )

    #    st.write(
    #        "API 결과 메시지:",
    #        data.get('result')
    #    )

        # 검색 결과 가져오기
        school_data = data.get('dataSearch', {})
        docs = school_data.get('content', [])

        if isinstance(docs, dict):
            docs = [docs]

        if docs:
            st.write("전체 검색 결과 수:", docs[0].get('totalCount'))
        else:
            st.write("검색 결과가 없습니다.")
            
        results = []

        for item in docs:
            university = {
                'region': item.get('region') or '지역 없음',
                'un': item.get('schoolName') or '대학교 정보 없음',
                'address': item.get('adres') or '주소 없음',
                'Ft': item.get('estType') or '설립 유형 없음'
            }

            results.append(university)

        return results

    except requests.RequestException as e:
        st.error(f'네트워크 오류: {e}')
        return []

    except (ValueError, AttributeError) as e:
        st.error(f'응답 데이터 처리 오류: {e}')
        return []
