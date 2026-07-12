"""
積立投資シミュレーター (Step2)
毎月定額を積み立てた場合の資産推移を計算します

機能:
- Step1: 単一パターンでのシミュレーション
- Step2: 複数パターン（悲観/中立/楽観）の比較シミュレーション
"""


def calculate_investment(monthly_amount, annual_rate, years):
    """
    積立投資のシミュレーション計算

    Args:
        monthly_amount: 月額積立額（円）
        annual_rate: 年利（%）例: 5 → 5%
        years: 積立期間（年）

    Returns:
        list: 年ごとのデータ [{'year': 年, 'principal': 元本, 'value': 評価額, 'profit': 運用益}, ...]
    """
    # 年利(%)を月利(小数)に変換
    # 例: 年利5% → 5 / 100 / 12 = 0.004166...
    monthly_rate = annual_rate / 100 / 12

    # 計算用の変数を初期化
    total_principal = 0  # 累計元本（実際に入金した金額の合計）
    total_value = 0      # 評価額（運用後の資産総額）

    # 年ごとの結果を保存するリスト
    results = []

    # 各年ごとに計算
    for year in range(1, years + 1):
        # その年の12ヶ月分を計算
        for month in range(12):
            # 元本を積み立て
            total_principal += monthly_amount

            # 複利計算: 既存資産に利息をつけて、新しい積立額を加える
            # 評価額 = (前月の評価額 × (1 + 月利)) + 今月の積立額
            total_value = total_value * (1 + monthly_rate) + monthly_amount

        # その年末時点の運用益を計算
        profit = total_value - total_principal

        # 年ごとのデータを記録
        results.append({
            'year': year,
            'principal': total_principal,
            'value': total_value,
            'profit': profit
        })

    return results


def format_currency(amount):
    """
    金額を読みやすい形式にフォーマット（万円単位、カンマ区切り）

    Args:
        amount: 金額（円）

    Returns:
        str: フォーマットされた文字列
    """
    # 円 → 万円に変換
    man_yen = amount / 10000
    # カンマ区切りで小数点1桁まで表示
    return f"{man_yen:,.1f}"


def print_results(monthly_amount, annual_rate, years, results, interval=1):
    """
    シミュレーション結果を表形式で出力

    Args:
        monthly_amount: 月額積立額（円）
        annual_rate: 年利（%）
        years: 積立期間（年）
        results: calculate_investment()の戻り値
        interval: 表示間隔（年）デフォルト=1（毎年）、3を指定すると3年ごと
    """
    print("\n" + "=" * 60)
    print("積立投資シミュレーション結果")
    print("=" * 60)
    print(f"条件: 月額{monthly_amount:,}円、年利{annual_rate}%、{years}年間")
    print("=" * 60)
    print(f"{'年':>3} | {'元本(万円)':>12} | {'評価額(万円)':>14} | {'運用益(万円)':>14}")
    print("-" * 60)

    # 各年のデータを出力（指定した間隔ごと）
    for data in results:
        # interval年ごと、または最終年は必ず表示
        if data['year'] % interval == 0 or data['year'] == years:
            print(f"{data['year']:>3} | {format_currency(data['principal']):>12} | "
                  f"{format_currency(data['value']):>14} | {format_currency(data['profit']):>14}")

    print("=" * 60)

    # 最終年のサマリー
    final = results[-1]
    print(f"\n【最終結果（{years}年後）】")
    print(f"  総投資額: {format_currency(final['principal'])}万円")
    print(f"  評価額  : {format_currency(final['value'])}万円")
    print(f"  運用益  : {format_currency(final['profit'])}万円")
    print(f"  利益率  : {(final['profit'] / final['principal'] * 100):.1f}%")
    print("\n※評価額は想定年利{0}%で計算した試算値です".format(annual_rate))
    print("※過去の実績は将来の成果を保証するものではありません\n")


def simulate_multiple_scenarios(monthly_amount, years):
    """
    複数シナリオ（悲観/中立/楽観）でシミュレーションを実行

    Args:
        monthly_amount: 月額積立額（円）
        years: 積立期間（年）

    Returns:
        dict: {
            'pessimistic': 悲観シナリオの結果,
            'neutral': 中立シナリオの結果,
            'optimistic': 楽観シナリオの結果
        }
    """
    # 3つのシナリオの年利設定
    scenarios = {
        'pessimistic': {'rate': 3.0, 'name': '悲観'},  # 低めの想定
        'neutral': {'rate': 5.0, 'name': '中立'},      # 標準的な想定
        'optimistic': {'rate': 7.0, 'name': '楽観'}    # 高めの想定
    }

    # 各シナリオでシミュレーション実行
    results = {}
    for key, scenario in scenarios.items():
        results[key] = {
            'rate': scenario['rate'],
            'name': scenario['name'],
            'data': calculate_investment(monthly_amount, scenario['rate'], years)
        }

    return results


def print_comparison_results(monthly_amount, years, scenarios, interval=1):
    """
    複数シナリオの比較結果を表形式で出力

    Args:
        monthly_amount: 月額積立額（円）
        years: 積立期間（年）
        scenarios: simulate_multiple_scenarios()の戻り値
        interval: 表示間隔（年）デフォルト=1（毎年）
    """
    print("\n" + "=" * 80)
    print("積立投資シミュレーション - 複数シナリオ比較")
    print("=" * 80)
    print(f"条件: 月額{monthly_amount:,}円、{years}年間")

    # 各シナリオの年利を表示
    pess = scenarios['pessimistic']
    neut = scenarios['neutral']
    opti = scenarios['optimistic']
    print(f"年利: {pess['name']}{pess['rate']}% / {neut['name']}{neut['rate']}% / {opti['name']}{opti['rate']}%")
    print("=" * 80)

    # ヘッダー
    print(f"{'年':>3} | {pess['name']+str(pess['rate'])+'%':>10} | "
          f"{neut['name']+str(neut['rate'])+'%':>10} | "
          f"{opti['name']+str(opti['rate'])+'%':>10} | {'差額':>10}")
    print("-" * 80)

    # 各年のデータを横並びで表示
    pess_data = pess['data']
    neut_data = neut['data']
    opti_data = opti['data']

    for i, year_data in enumerate(neut_data):
        year = year_data['year']

        # interval年ごと、または最終年のみ表示
        if year % interval == 0 or year == years:
            # 各シナリオの評価額を取得
            pess_value = pess_data[i]['value']
            neut_value = neut_data[i]['value']
            opti_value = opti_data[i]['value']
            diff = opti_value - pess_value  # 楽観と悲観の差額

            print(f"{year:>3} | {format_currency(pess_value):>10} | "
                  f"{format_currency(neut_value):>10} | "
                  f"{format_currency(opti_value):>10} | "
                  f"{format_currency(diff):>10}")

    print("=" * 80)

    # 最終結果のサマリー
    print(f"\n【{years}年後の比較】")

    # 元本は全シナリオ共通
    principal = pess_data[-1]['principal']
    print(f"  元本: {format_currency(principal)}万円（全シナリオ共通）\n")

    for key in ['pessimistic', 'neutral', 'optimistic']:
        scenario = scenarios[key]
        final = scenario['data'][-1]
        print(f"  {scenario['name']}({scenario['rate']}%): "
              f"{format_currency(final['value'])}万円 "
              f"(運用益 {format_currency(final['profit'])}万円)")

    # 最大差額
    max_diff = opti_data[-1]['value'] - pess_data[-1]['value']
    print(f"\n  最大差額: {format_currency(max_diff)}万円 (楽観 - 悲観)")

    print("\n※これらの年利は仮定のシナリオであり、予測ではありません")
    print("※実際のリターンは毎年変動し、マイナスになる年もあります")
    print("※過去の実績は将来を保証するものではありません\n")


def main():
    """
    メイン処理: 入力受付 → 計算 → 結果出力
    """
    print("\n=== 積立投資シミュレーター ===\n")

    try:
        # モード選択
        print("シミュレーションモードを選択してください:")
        print("  1: 単一パターン（年利を指定）")
        print("  2: 複数パターン比較（悲観3%/中立5%/楽観7%）")
        mode = input("モード (1 or 2): ").strip()

        if mode not in ['1', '2']:
            print("エラー: 1 または 2 を入力してください")
            return

        # 共通の入力
        monthly_amount = int(input("月額積立額（円）: "))
        years = int(input("積立期間（年）: "))

        # 入力値の妥当性チェック
        if monthly_amount <= 0 or years <= 0:
            print("エラー: 正の数値を入力してください")
            return

        if mode == '1':
            # 単一パターンモード
            annual_rate = float(input("想定年利（%）: "))

            if annual_rate < 0:
                print("エラー: 年利は0以上を入力してください")
                return

            # シミュレーション実行
            results = calculate_investment(monthly_amount, annual_rate, years)

            # 結果を表示（3年ごと）
            print_results(monthly_amount, annual_rate, years, results, interval=3)

        else:
            # 複数パターン比較モード
            # シミュレーション実行（3つのシナリオ）
            scenarios = simulate_multiple_scenarios(monthly_amount, years)

            # 比較結果を表示（3年ごと）
            print_comparison_results(monthly_amount, years, scenarios, interval=3)

    except ValueError:
        print("エラー: 数値を正しく入力してください")
    except KeyboardInterrupt:
        print("\n\nシミュレーションを中断しました")


# このファイルが直接実行された場合のみmain()を実行
if __name__ == "__main__":
    main()
