import pickle 
import pprint
import os

def load_and_view_pickle(file_path):
    try:
        if not os.path.exists(file_path):
        # ファイルパスを含めたエラーメッセージを渡す
            raise FileNotFoundError(f"ファイル '{file_path}' が見つかりません。")
        with open(file_path,'rb') as f:
            data = pickle.load(f)

        print(f"file_path:{file_path}")
        print(type(data))

        # .fit()メソッド実行時に学習に使用された特徴量の名前のリスト（またはNumPy配列）を自動的に保存する
        if hasattr(data,'feature_names_in_'):
            model_features = data.feature_names_in_
            print("\n🌳 モデルが使用した特徴量名 (feature_names_in_):")
            pprint.pprint(model_features)
        else:
            print("注意: 読み込んだオブジェクトは .shape 属性を持ちません。")
            if isinstance(data, (list, dict)):
                print("中身の一部:")
                pprint.pprint(data)
    
    except FileNotFoundError as e:
        print(f"ファイルエラー:{e}")
    except Exception as e:
        print(f"読み込み中に予期せぬエラーが発生しました: {e}")

file_to_load = 'random_forest_model.pkl'
load_and_view_pickle(file_to_load)