#!/usr/bin/env python3
import time
from datetime import datetime
import requests
from bs4 import BeautifulSoup
from line import broadcast_message

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0 Win64; x64) AppleWebKit/537.36"


def check_availability(url: str) -> bool:
    """
    指定URLの商品がカート追加可能か確認
    Trueでカート追加可能
    """
    try:
        headers = {"User-Agent": USER_AGENT}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # カート追加ボタンあり
        cart_button = soup.find("a", id="js_m_submitRelated")
        if cart_button:
            return True

        # 販売休止テキストあり
        sales_info = soup.find("div", class_="salesInfo")
        if sales_info and "販売休止中" in sales_info.get_text():
            return False

        # それ以外はFalse
        return False

    except requests.RequestException as e:
        print(f"[Error] リクエスト失敗: {e}")
        return False
    except Exception as e:
        print(f"[Error] 予期しないエラー: {e}")
        return False


def loop(url: str, interval: int):
    """定期監視ループ"""
    print(f"監視開始: {url}")
    print(f"チェック間隔: {interval}秒")

    previous_status = None

    while True:
        try:
            is_available = check_availability(url)

            if is_available != previous_status:
                if is_available:
                    broadcast_message(f"在庫あり！カート追加可能です\n{url}")
                    print(f"在庫あり！カート追加可能です\n{url}")
                else:
                    broadcast_message(f"販売休止中: \n{url}")
                    print(f"販売休止中: \n{url}")
            else:
                status_text = "在庫あり" if is_available else "販売休止中"
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"[{timestamp}] {status_text} (変化なし)")

            time.sleep(interval)

        except KeyboardInterrupt:
            print("\n監視を終了します。")
            break
        except Exception as e:
            broadcast_message(f"[Error] 監視ループエラー: {e}")
            print(f"[Error] 監視ループエラー: {e}")
            time.sleep(interval)
