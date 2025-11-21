import os
import json
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv

from app.llm_client import GeminiClient
from app.storage.repo import transaction_repo
from app.services.classifier import nb_classifier
from app.services.forecast import arima_forecaster
from app.services.anomaly import anomaly_detector
from app.schemas import BackendPayload, DualOutput

load_dotenv()


class Orchestrator:
    def __init__(self, llm_client: GeminiClient):
        self.llm_client = llm_client
        self.repo = transaction_repo
        self.classifier = nb_classifier
        self.forecaster = arima_forecaster
        self.anomaly = anomaly_detector
    
    def process_message(self, user_text: str, channel: str = "streamlit", user_id: str = "user_001") -> dict:
        dual_output = self.llm_client.generate(user_text, channel, user_id)
        
        assistant_view = dual_output.assistant_view
        payload = dual_output.backend_payload
        
        if payload.errors:
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "error"
            }
        
        if payload.clarifications:
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "need_clarification"
            }
        
        if payload.intent == "add_transaction" and payload.transaction:
            transaction_id = self._handle_add_transaction(payload, user_id, channel)
            
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "success",
                "transaction_id": transaction_id
            }
        
        elif payload.intent == "forecast":
            forecast_result = self._handle_forecast(user_id, payload)
            insights = forecast_result.get("message", "")
            
            assistant_view += f"\n\n📈 {insights}"
            
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "success",
                "forecast": forecast_result
            }
        
        elif payload.intent == "monthly_report":
            report = self._handle_monthly_report(user_id)
            
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "success",
                "report": report
            }
        
        elif payload.intent == "anomaly_explain":
            anomaly_result = self._handle_anomaly(user_id, payload)
            insights = anomaly_result.get("message", "")
            
            assistant_view += f"\n\n🔍 {insights}"
            
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "success",
                "anomalies": anomaly_result
            }
        
        else:
            return {
                "assistant_view": assistant_view,
                "payload": payload.model_dump(),
                "status": "success"
            }
    
    def _handle_add_transaction(self, payload: BackendPayload, user_id: str, channel: str) -> int:
        transaction = payload.transaction
        
        if payload.analysis.need_classifier:
            category, confidence = self.classifier.get_category_confidence(transaction)
            transaction.category = category
        
        transaction_dict = transaction.model_dump()
        transaction_id = self.repo.save_transaction(transaction_dict, user_id, channel)
        
        if payload.analysis.need_anomaly_check:
            transactions = self.repo.get_transactions(user_id, limit=100)
            self.anomaly.detect([t for t in transactions], window_days=30)
        
        return transaction_id
    
    def _handle_forecast(self, user_id: str, payload: BackendPayload) -> dict:
        horizon_days = payload.analysis.forecast_horizon_days or 30
        transactions = self.repo.get_transactions(user_id, limit=100)
        
        forecast_result = self.forecaster.forecast(transactions, horizon_days)
        
        if forecast_result.get("success"):
            self.repo.save_analysis(user_id, "forecast", forecast_result)
        
        return forecast_result
    
    def _handle_monthly_report(self, user_id: str) -> dict:
        now = datetime.now()
        summary = self.repo.get_monthly_summary(user_id, now.year, now.month)
        
        report = {
            "year": now.year,
            "month": now.month,
            "summary": summary
        }
        
        self.repo.save_analysis(user_id, "monthly_report", report)
        
        return report
    
    def _handle_anomaly(self, user_id: str, payload: BackendPayload) -> dict:
        transactions = self.repo.get_transactions(user_id, limit=100)
        anomaly_result = self.anomaly.detect(transactions, window_days=30)
        
        if anomaly_result.get("success"):
            self.repo.save_analysis(user_id, "anomaly", anomaly_result)
        
        return anomaly_result


def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "user_id" not in st.session_state:
        st.session_state.user_id = "user_001"
    if "show_debug" not in st.session_state:
        st.session_state.show_debug = False


def render_sidebar(orchestrator: Orchestrator):
    st.sidebar.title("🤖 CuanBot v0.1")
    st.sidebar.markdown("**Channel:** Streamlit")
    st.sidebar.markdown(f"**User ID:** {st.session_state.user_id}")
    
    st.sidebar.divider()
    
    if st.sidebar.button("📊 Laporan Bulan Ini", use_container_width=True):
        result = orchestrator.process_message(
            "Tampilkan laporan bulan ini",
            channel="streamlit",
            user_id=st.session_state.user_id
        )
        
        report = result.get("report", {})
        summary = report.get("summary", {})
        
        st.sidebar.success("**Laporan Bulanan**")
        st.sidebar.metric("💰 Pemasukan", f"Rp {summary.get('income', 0):,.0f}")
        st.sidebar.metric("💸 Pengeluaran", f"Rp {summary.get('expense', 0):,.0f}")
        st.sidebar.metric("📈 Net", f"Rp {summary.get('net', 0):,.0f}")
        
        if summary.get('categories'):
            st.sidebar.markdown("**Per Kategori:**")
            for cat, data in summary['categories'].items():
                st.sidebar.text(f"• {cat}: Rp {data['total']:,.0f}")
    
    if st.sidebar.button("🔮 Prediksi 30 Hari", use_container_width=True):
        result = orchestrator.process_message(
            "Prediksi pengeluaran 30 hari ke depan",
            channel="streamlit",
            user_id=st.session_state.user_id
        )
        
        forecast = result.get("forecast", {})
        if forecast.get("success"):
            st.sidebar.success("**Prediksi 30 Hari**")
            st.sidebar.metric(
                "Total Estimasi",
                f"Rp {forecast.get('total_forecast', 0):,.0f}"
            )
            st.sidebar.metric(
                "Rata-rata/Hari",
                f"Rp {forecast.get('average_daily', 0):,.0f}"
            )
        else:
            st.sidebar.warning(forecast.get("message", "Tidak cukup data"))
    
    st.sidebar.divider()
    st.session_state.show_debug = st.sidebar.checkbox("🐛 Debug Mode", value=st.session_state.show_debug)


def render_chat_message(role: str, content: str, payload: dict = None):
    with st.chat_message(role):
        st.markdown(content)
        
        if payload and st.session_state.show_debug:
            with st.expander("🔍 Payload Debug"):
                st.json(payload)


def main():
    st.set_page_config(
        page_title="CuanBot v0.1",
        page_icon="🤖",
        layout="wide"
    )
    
    init_session_state()
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("⚠️ GEMINI_API_KEY tidak ditemukan. Silakan set di file .env")
        st.stop()
    
    llm_client = GeminiClient(api_key=api_key, timezone=os.getenv("ORG_TIMEZONE", "Asia/Jakarta"))
    orchestrator = Orchestrator(llm_client)
    
    render_sidebar(orchestrator)
    
    st.title("💰 CuanBot - Asisten Keuangan UMKM")
    st.caption("Versi 0.1 • Streamlit + Gemini")
    
    for msg in st.session_state.messages:
        render_chat_message(msg["role"], msg["content"], msg.get("payload"))
    
    if prompt := st.chat_input("Ketik pesan Anda... (misal: 'Beli plastik kemasan 120rb tunai')"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        render_chat_message("user", prompt)
        
        with st.spinner("⏳ Memproses..."):
            result = orchestrator.process_message(
                user_text=prompt,
                channel="streamlit",
                user_id=st.session_state.user_id
            )
        
        assistant_view = result.get("assistant_view", "Maaf, terjadi kesalahan.")
        payload = result.get("payload", {})
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_view,
            "payload": payload
        })
        
        render_chat_message("assistant", assistant_view, payload)
        
        st.rerun()


if __name__ == "__main__":
    main()
