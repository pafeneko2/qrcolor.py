import streamlit as st
import qrcode
import io

st.title("🌈QRCordカラーメーカー🌈")
with st.form(key = "url-input",clear_on_submit=True):
    url = st.text_input("URL:")
    color = {
    "🖤 ブラック": "#000000",
    "💙 ブルー": "#007BFF",
    "❤️ レッド": "#FF0000",
    "💚 グリーン": "#00C851",
    "💜 パープル": "#9C27B0"
}
    color_name = st.selectbox("色を選択してください",color)
    button = st.form_submit_button("変換")


if url:
    fill_color = color[color_name]
    back_color = "#FFFFFF"  # 背景は白固定

    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)

    with io.BytesIO() as f:
        img.save(f,format="PNG")
        png = f.getvalue()
    st.write(url)
    st.image(png)
    st.download_button("Download",data = png,file_name="qrcolor.png")

