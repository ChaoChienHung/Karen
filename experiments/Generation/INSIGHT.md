# Generation — INSIGHT

跨家族的發現寫在這裡；單一家族的寫在家族自己的 `INSIGHT.md`。事實與假設分開，每個結果都註明資料版本與 run 名稱。

## 事實

- 2026-12-23：`Llama/scratch` 的 RoPE 從來沒有成功跑過。`_rope_cache` 回傳的角度只有 head_dim 的一半，
  而 `_rotate_half` 用的是交錯配對，所以任何一次 forward 都會在維度上對不起來。修正後旋轉保長度、
  位置 0 不變。此前沒有任何以這個變體記錄的 run，所以沒有結果受影響。

## 假設

- 兩個 `scratch/` 變體的差距應該主要來自 RoPE 與 RMSNorm，而不是參數量；要在同樣的 d_model、層數與
  資料下比較才算數。尚未驗證。
