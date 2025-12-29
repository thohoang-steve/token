import streamlit as st
import tiktoken

def count_tokens(text, model):
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

# Cấu hình trang
st.set_page_config(page_title="Token Counter & Optimizer", layout="wide")

st.title("🛠️ Prompt Token Optimizer")
st.markdown("Công cụ giúp bạn kiểm soát độ dài và tối ưu hóa chi phí cho Prompt.")

# Giao diện chính
col1, col2 = st.columns([2, 1])

with col1:
    model_choice = st.selectbox("Chọn mô hình AI:", ["gpt-4", "gpt-3.5-turbo", "gpt-4-turbo"])
    user_prompt = st.text_area("Nhập Prompt của bạn tại đây:", height=300, placeholder="Dán nội dung prompt cần tối ưu...")

with col2:
    st.subheader("Chỉ số Token")
    if user_prompt:
        num_tokens = count_tokens(user_prompt, model_choice)
        
        # Hiển thị số lượng token với màu sắc cảnh báo
        if num_tokens < 1000:
            st.success(f"Tokens: {num_tokens}")
        elif num_tokens < 4000:
            st.warning(f"Tokens: {num_tokens}")
        else:
            st.error(f"Tokens: {num_tokens} (Quá dài)")

        # Ước tính chi phí (giá giả định gpt-4)
        cost = (num_tokens / 1000) * 0.03
        st.metric("Chi phí ước tính (Input)", f"${cost:.4f}")
        
        # Thanh tiến trình dung lượng (giả định giới hạn 8k)
        progress = min(num_tokens / 8192, 1.0)
        st.write(f"Độ chiếm dụng ngữ cảnh (Context Window):")
        st.progress(progress)

# Phần hướng dẫn tối ưu
st.divider()
st.subheader("💡 Gợi ý tối ưu nhanh")
c1, c2, c3 = st.columns(3)

with c1:
    st.info("**Rút gọn câu**\n\nThay thế 'Tôi muốn bạn hãy viết một đoạn văn về' bằng 'Viết đoạn văn về'.")
with c2:
    st.info("**Sử dụng Delimiters**\n\nDùng `###` hoặc `---` để ngăn cách các phần thay vì giải thích bằng lời.")
with c3:
    st.info("**Ngôn ngữ**\n\nTiếng Việt tốn khoảng 2-3 token/từ. Nếu có thể, hãy dùng từ mượn hoặc từ ghép ngắn.")