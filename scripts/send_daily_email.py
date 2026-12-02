#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import smtplib
import ssl
import time
from datetime import datetime, timedelta, timezone
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.image import MIMEImage
from email.utils import formatdate, make_msgid
from email import encoders


def env(name: str, default: str = "") -> str:
    return (os.getenv(name, default) or default or "").strip()


def split_recipients(s: str) -> list[str]:
    if not s:
        return []
    parts = re.split(r"[,\s;]+", s.strip())
    return [p for p in (x.strip() for x in parts) if p]


def kst_now() -> datetime:
    return datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=9)))


def kst_yesterday_ymd() -> str:
    return (kst_now() - timedelta(days=1)).strftime("%Y-%m-%d")


def read_text(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""


def read_bytes(path: str) -> bytes:
    try:
        with open(path, "rb") as f:
            return f.read()
    except Exception:
        return b""


def build_subject(kst_stamp: str, mode_daily: bool, mode_voc: bool, mode_blog: bool, mode_weekly: bool = False, report_period: str = "") -> str:
    if mode_weekly:
        return f"[CSK E-COMM] Weekly Digest (7D: {report_period}) - {kst_stamp}".strip()
    mode = "FULL"
    if mode_daily:
        mode = "DAILY ONLY"
    elif mode_voc:
        mode = "VOC ONLY"
    elif mode_blog:
        mode = "BLOG ONLY"
    return f"[CSK E-COMM] Daily Update ({mode}) - {kst_stamp}".strip()


def html_escape(s: str) -> str:
    return (
        (s or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


def inject_base_href(html: str, base_href: str) -> str:
    if not html or not base_href:
        return html
    if re.search(r"(?is)<base\s+[^>]*href=", html):
        return html
    m = re.search(r"(?is)<head[^>]*>", html)
    if not m:
        return html
    insert_at = m.end()
    base_tag = f'\n  <base href="{base_href.rstrip("/") + "/"}">\n'
    return html[:insert_at] + base_tag + html[insert_at:]


def build_email_cover_html(
    report_date: str,
    daily_url: str,
    hub_url: str,
    inline_img_cid: str | None,
    missing_reason: str | None = None,
    mode_weekly: bool = False,
    report_period: str = "",
) -> str:
    digest_type = "Weekly" if mode_weekly else "Daily"
    report_label = "집계 기간" if mode_weekly else "기준일"
    report_display = report_period if mode_weekly else report_date
    btn_primary = (
        f'<a href="{html_escape(daily_url)}" '
        f'style="display:inline-block;background:#002d72;color:#fff;text-decoration:none;'
        f'font-weight:800;font-size:13px;padding:10px 14px;border-radius:12px;">Open {digest_type} Report</a>'
        if daily_url else
        '<span style="display:inline-block;background:#94a3b8;color:#fff;font-weight:800;'
        f'font-size:13px;padding:10px 14px;border-radius:12px;">{digest_type} link unavailable</span>'
    )
    btn_secondary = (
        f'<a href="{html_escape(hub_url)}" '
        f'style="display:inline-block;background:#ffffff;color:#0f172a;text-decoration:none;'
        f'font-weight:800;font-size:13px;padding:10px 14px;border-radius:12px;'
        f'border:1px solid #e2e8f0;margin-left:8px;">Open Hub</a>'
        if hub_url else
        ''
    )

    warn = ""
    if missing_reason:
        warn = f"""
          <tr>
            <td style="padding:12px 18px;background:#fff7ed;border:1px solid #fed7aa;border-radius:14px;">
              <div style="font-weight:900;color:#9a3412;font-size:13px;">주의</div>
              <div style="margin-top:6px;color:#9a3412;font-size:12px;line-height:1.6;">{html_escape(missing_reason)}</div>
            </td>
          </tr>
          <tr><td style="height:12px"></td></tr>
        """

    if inline_img_cid:
        preview_block = f"""
          <tr>
            <td style="padding:0 0 6px 0;color:#64748b;font-size:12px;font-weight:700;">
              Preview (static)
            </td>
          </tr>
          <tr>
            <td style="border:1px solid #e2e8f0;border-radius:16px;overflow:hidden;background:#ffffff;">
              <img src="cid:{inline_img_cid}" alt="{digest_type} Digest Preview"
                   style="display:block;width:100%;max-width:900px;height:auto;border:0;margin:0;" />
            </td>
          </tr>
          <tr><td style="height:14px"></td></tr>
        """
    else:
        preview_block = """
          <tr>
            <td style="padding:12px 18px;border:1px dashed #cbd5e1;border-radius:14px;color:#64748b;font-size:12px;line-height:1.6;">
              프리뷰 이미지(PNG)가 없어서 메일 본문에는 링크/첨부로만 전달됩니다.<br/>
              (가능하면 CI에서 리포트를 PNG/PDF로 렌더링해서 같이 첨부하면 “그대로” 보입니다.)
            </td>
          </tr>
          <tr><td style="height:14px"></td></tr>
        """

    return f"""<!doctype html>
<html>
  <body style="margin:0;background:#f6f8fb;font-family:Arial,Helvetica,sans-serif;color:#0f172a;">
    <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#f6f8fb;">
      <tr>
        <td align="center" style="padding:22px 10px;">
          <table role="presentation" width="900" cellspacing="0" cellpadding="0"
                 style="max-width:900px;width:100%;background:#ffffff;border:1px solid #eef2f7;border-radius:18px;">
            <tr>
              <td style="padding:18px 18px 14px;">
                <div style="font-size:18px;font-weight:900;">CSK E-COMM · {digest_type} Digest</div>
                <div style="margin-top:6px;font-size:13px;color:#64748b;font-weight:700;">
                  {report_label}: <span style="color:#0f172a;font-weight:900;">{html_escape(report_display)}</span>
                </div>
                <div style="margin-top:14px;">
                  {btn_primary}
                  {btn_secondary}
                </div>
                <div style="margin-top:10px;font-size:12px;color:#64748b;line-height:1.6;">
                  * Gmail/Outlook는 보안상 스크립트·외부CSS(Tailwind 등)를 차단해서 “웹 리포트 HTML”을 본문에 그대로 렌더링할 수 없습니다.<br/>
                  * 아래 프리뷰는 정적 이미지이며, 전체 리포트는 링크 또는 첨부파일(HTML/PNG)을 확인해주세요.
                </div>
              </td>
            </tr>
          </table>

          <table role="presentation" width="900" cellspacing="0" cellpadding="0"
                 style="max-width:900px;width:100%;margin-top:14px;">
            {warn}
            {preview_block}
            <tr>
              <td style="font-size:11px;color:#94a3b8;line-height:1.6;">
                첨부: {digest_type}Digest_{html_escape(report_date)}.html (원본) / (옵션) {digest_type}Digest_{html_escape(report_date)}.png
              </td>
            </tr>
          </table>

        </td>
      </tr>
    </table>
  </body>
</html>
"""


def send_email_mixed_with_inline_image(
    host: str,
    port: int,
    user: str,
    password: str,
    to_list: list[str],
    subject: str,
    text_fallback: str,
    html_body: str,
    inline_png_cid: str | None,
    inline_png_bytes: bytes | None,
    attachments: list[tuple[str, str, bytes]],
):
    msg = MIMEMultipart("mixed")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = ", ".join(to_list)
    msg["Date"] = formatdate(localtime=True)

    related = MIMEMultipart("related")
    alt = MIMEMultipart("alternative")
    alt.attach(MIMEText(text_fallback or "", "plain", "utf-8"))
    alt.attach(MIMEText(html_body or "", "html", "utf-8"))
    related.attach(alt)

    if inline_png_cid and inline_png_bytes:
        img = MIMEImage(inline_png_bytes, _subtype="png")
        img.add_header("Content-ID", f"<{inline_png_cid}>")
        img.add_header("Content-Disposition", "inline", filename="daily_preview.png")
        # ✅ 호환성 강화
        # MIMEImage already encodes payload as base64; do not encode it twice.
        related.attach(img)

    msg.attach(related)

    # The CID image above is embedded in the MIME related part, so it displays
    # inside the email body even when external images are blocked. Keep a
    # separate PNG attachment for downloading the complete report.
    if inline_png_cid and inline_png_bytes:
        assert f"cid:{inline_png_cid}" in html_body, "Inline PNG CID missing from HTML body"

    for filename, subtype, b in attachments:
        if not b:
            continue
        if subtype == "html":
            part = MIMEText(b.decode("utf-8", errors="ignore"), "html", "utf-8")
            part.add_header("Content-Disposition", "attachment", filename=filename)
        elif subtype == "png":
            part = MIMEImage(b, _subtype="png")
            part.add_header("Content-Disposition", "attachment", filename=filename)
        else:
            part = MIMEApplication(b, _subtype=subtype)
            part.add_header("Content-Disposition", "attachment", filename=filename)
        msg.attach(part)

    # Only retry before the SMTP DATA submission starts. A successful
    # sendmail response means accepted even when QUIT subsequently fails.
    ports = [port]
    if host.lower() == "smtp.gmail.com" and port in (465, 587):
        ports.append(465 if port == 587 else 587)

    for active_port in ports:
        for attempt in range(1, 4):
            smtp = None
            phase = "connect"
            try:
                context = ssl.create_default_context()
                if active_port == 465:
                    smtp = smtplib.SMTP_SSL(host, active_port, timeout=60, context=context)
                else:
                    smtp = smtplib.SMTP(host, active_port, timeout=60)
                phase = "tls"
                smtp.ehlo()
                if active_port != 465:
                    smtp.starttls(context=context)
                    smtp.ehlo()
                phase = "auth"
                # Alternate standard AUTH challenge/response format after a
                # disconnect. TLS/certificate checks remain mandatory.
                smtp.login(user, password, initial_response_ok=(attempt % 2 == 1))
                print(f"[SMTP] AUTH OK on port {active_port}", flush=True)
                phase = "submit"
                refused = smtp.sendmail(user, to_list, msg.as_string())
                phase = "accepted"
                if refused:
                    accepted = len(to_list) - len(refused)
                    print(f"[SMTP PARTIAL] accepted={accepted}; refused={len(refused)}", flush=True)
                    raise RuntimeError("Partial SMTP acceptance: do not retry the full recipient list")
                print(f"[OK] SMTP accepted message on port {active_port}; recipients={len(to_list)}", flush=True)
                return
            except (smtplib.SMTPAuthenticationError, smtplib.SMTPSenderRefused,
                    smtplib.SMTPRecipientsRefused):
                print(f"[SMTP ERROR] phase={phase}; rejected; no automatic whole-list resend", flush=True)
                raise
            except (smtplib.SMTPException, TimeoutError, ConnectionError, OSError) as exc:
                print(f"[WARN] SMTP port {active_port}, attempt {attempt}/3, phase={phase}, error={type(exc).__name__}", flush=True)
                if phase in ("submit", "accepted"):
                    print("[SMTP UNCERTAIN] Submission may have started; do not resend without verification", flush=True)
                    raise
                if attempt < 3:
                    time.sleep(15 * attempt)
                elif active_port == ports[-1]:
                    raise
            finally:
                if smtp is not None:
                    try:
                        smtp.close()
                    except Exception:
                        pass


def main():
    smtp_host = env("SMTP_HOST")
    smtp_port = int(env("SMTP_PORT", "587") or "587")
    smtp_user = env("SMTP_USER")
    smtp_pass = env("SMTP_PASS")

    to_list = split_recipients(env("DAILY_RECIPIENTS"))
    # Permanent additional recipient from 2026-11-12 KST onward.
    # Keep the workflow's existing recipients; append case-insensitively.
    na_yeon_recipient = "NaYeon.Kwak@columbia.com"
    if na_yeon_recipient.lower() not in {address.lower() for address in to_list}:
        to_list.append(na_yeon_recipient)
    if not smtp_host:
        raise RuntimeError("Missing SMTP_HOST")
    if not smtp_user:
        raise RuntimeError("Missing SMTP_USER")
    if not smtp_pass:
        raise RuntimeError("Missing SMTP_PASS")
    if not to_list:
        raise RuntimeError("Missing DAILY_RECIPIENTS")
    required = [
        "hugh.kang@columbia.com", "HMKim@columbia.com",
        "DaHae.Kim@columbia.com", "Juwon.Lee@columbia.com",
        "SeonYoung.Jang@columbia.com", "Brian.Han@columbia.com",
        "NaYeon.Kwak@columbia.com",
    ]
    seen = {addr.lower() for addr in to_list}
    for address in required:
        if address.lower() not in seen:
            to_list.append(address)
            seen.add(address.lower())
    # Prevent accidental duplicate delivery to the same mailbox.
    to_list = list(dict((address.lower(), address) for address in to_list).values())
    test_recipient = env("DAILY_DIGEST_TEST_RECIPIENT")
    if test_recipient:
        if test_recipient.lower() != "hugh.kang@columbia.com":
            raise RuntimeError("Test recipient must be the report owner's address")
        to_list = ["hugh.kang@columbia.com"]

    print(f"[INFO] Final recipient count: {len(to_list)}", flush=True)

    hub_url = env("HUB_URL")
    kst_stamp = env("KST_STAMP") or kst_now().strftime("%Y.%m.%d (%a) %H:%M KST")

    mode_daily = env("MODE_DAILY_ONLY").lower() == "true"
    mode_voc = env("MODE_VOC_ONLY").lower() == "true"
    mode_blog = env("MODE_BLOG_ONLY").lower() == "true"
    mode_weekly = env("REPORT_MODE", "daily").strip().lower() == "weekly"

    report_date = env("REPORT_DATE") or kst_yesterday_ymd()
    date_end = datetime.strptime(report_date, "%Y-%m-%d")
    report_period = f"{(date_end - timedelta(days=6)).strftime('%Y-%m-%d')} ~ {report_date}" if mode_weekly else report_date
    subject = build_subject(kst_stamp, mode_daily, mode_voc, mode_blog, mode_weekly, report_period)
    if test_recipient:
        subject = "[TEST] " + subject

    report_folder = "weekly" if mode_weekly else "daily"
    report_file_stem = f"END_{report_date}" if mode_weekly else report_date
    digest_type = "Weekly" if mode_weekly else "Daily"
    default_html_path = f"reports/daily_digest/{report_folder}/{report_file_stem}.html"
    html_path = env("DAILY_DIGEST_HTML_PATH") or default_html_path
    html_report = read_text(html_path)

    default_png_path = f"reports/daily_digest/{report_folder}/{report_file_stem}.png"
    png_path = env("DAILY_DIGEST_PNG_PATH") or default_png_path
    png_bytes = read_bytes(png_path)

    # Production contract: HTML and a valid PNG must both be attached.
    # Fail before opening SMTP rather than silently sending a links-only email.
    if not html_report:
        raise RuntimeError(f"Required HTML attachment is missing: {html_path}")
    if not png_bytes or not png_bytes.startswith(bytes.fromhex("89504e470d0a1a0a")):
        raise RuntimeError(f"Required PNG attachment is missing or invalid: {png_path}")

    base = hub_url.rstrip("/") if hub_url else ""
    report_url = f"{base}/{default_html_path}" if base else ""
    hub_link = f"{base}/reports/daily_digest/index.html" if base else ""

    attachments: list[tuple[str, str, bytes]] = []

    # Preserve exact-date and PNG checks; report attribution anomalies explicitly.
    import json
    import math
    from io import BytesIO
    from PIL import Image
    with Image.open(BytesIO(png_bytes)) as image:
        if image.format != "PNG" or min(image.size) <= 0:
            raise RuntimeError("Invalid report PNG dimensions or format")
        image.verify()

    cache_path = f"reports/daily_digest/data/{report_folder}/{report_file_stem}.json"
    with open(cache_path, "r", encoding="utf-8") as quality_file:
        quality_bundle = json.load(quality_file)
    expected_start = (date_end - timedelta(days=6)).strftime("%Y-%m-%d") if mode_weekly else report_date
    if quality_bundle.get("end_date") != report_date or quality_bundle.get("mode") != report_folder or quality_bundle.get("period") != {"start": expected_start, "end": report_date}:
        raise RuntimeError("Report cache date/mode mismatch")
    rows = quality_bundle.get("channel_snapshot") or []
    paid_rows = quality_bundle.get("paid_detail") or []
    def sessions(row):
        v = float(row["sessions"])
        if not math.isfinite(v) or v < 0:
            raise RuntimeError("Invalid session metric")
        return v
    def required_row(items, key, value):
        found = [r for r in items if str(r.get(key, "")).strip().lower() == value]
        if len(found) != 1:
            raise RuntimeError(f"Missing or duplicate QA row: {value}")
        return found[0]
    def unresolved(label):
        return str(label).strip().lower() in {"etc", "other", "(other)", "(not set)", "(not provided)", "unassigned", "data not available", "미분류", "기타", ""}
    def shares(bundle):
        snap = bundle.get("channel_snapshot") or []
        detail = bundle.get("paid_detail") or []
        total = sessions(required_row(snap, "bucket", "total"))
        paid = sessions(required_row(snap, "bucket", "paid ad"))
        etc = sessions(required_row(snap, "bucket", "etc"))
        leaves = [r for r in detail if str(r.get("sub_channel", "")).strip().lower() != "total"]
        if total <= 0 or paid <= 0 or not leaves:
            raise RuntimeError("Cannot calculate ETC/paid denominator")
        if not math.isclose(sum(sessions(r) for r in leaves), paid, abs_tol=0.01):
            raise RuntimeError("Paid session breakdown does not reconcile")
        if abs(sum(sessions(r) for r in snap if str(r.get("bucket", "")).lower() != "total") - total) / total > 0.01:
            raise RuntimeError("Channel session breakdown does not reconcile")
        return etc / total, sum(sessions(r) for r in leaves if unresolved(r.get("sub_channel"))) / paid
    # Attribution diagnostics are advisory; never delay an exact-date PNG.
    warnings = []
    etc_share = paid_share = None
    try:
        etc_share, paid_share = shares(quality_bundle)
        print(f"[QA] Overall ETC={etc_share:.2%}; Paid unresolved={paid_share:.2%}", flush=True)
        if paid_share >= 0.05 or etc_share >= 0.15:
            warnings.append("유입 채널 미분류 비중이 높아 채널별 수치는 잠정치입니다.")
    except (RuntimeError, ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        print(f"[WARN] Attribution QA: {exc}", flush=True)
        warnings.append("채널 분류 정합성 검증 미완료: 채널별 수치는 잠정치입니다.")
    try:
        prev_end = (date_end - timedelta(days=7)).strftime("%Y-%m-%d")
        prev_stem = f"END_{prev_end}" if mode_weekly else prev_end
        prev_path = f"reports/daily_digest/data/{report_folder}/{prev_stem}.json"
        with open(prev_path, "r", encoding="utf-8") as previous_file:
            previous = json.load(previous_file)
        if previous.get("end_date") != prev_end or previous.get("mode") != report_folder:
            raise RuntimeError("Comparison cache date/mode mismatch")
        prev_etc, prev_paid = shares(previous)
        if etc_share is not None and paid_share is not None:
            for label, now, before in (("Overall ETC", etc_share, prev_etc), ("Paid unresolved", paid_share, prev_paid)):
                if now >= 2 * before and now - before >= 0.02:
                    warnings.append(f"{label}: {before:.2%} → {now:.2%} (전주 대비 급증)")
    except (OSError, RuntimeError, ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        print(f"[WARN] Comparison QA: {exc}", flush=True)
        warnings.append("전주 비교 검증 미완료.")
    share_text = f"전체 ETC {etc_share:.2%}, Paid 미분류 {paid_share:.2%}. " if etc_share is not None and paid_share is not None else ""
    missing_reason = ("잠정 집계 / Provisional: " + share_text + " ".join(warnings) + " 원천 갱신 후 정정될 수 있습니다.") if warnings else None

    if not html_report:
        missing_reason = f"{digest_type} report HTML 파일을 찾지 못했습니다. (expected: {html_path})"
    else:
        base_href = f"{base}/reports/daily_digest/{report_folder}/" if base else ""
        html_for_attach = inject_base_href(html_report, base_href)
        attachments.append((f"{digest_type}Digest_{report_date}.html", "html", html_for_attach.encode("utf-8")))

    inline_cid = None
    if png_bytes:
        inline_cid = make_msgid(domain="csk.local")[1:-1]  # remove <>
        attachments.append((f"{digest_type}Digest_{report_date}.png", "png", png_bytes))

    html_body = build_email_cover_html(
        report_date=report_date,
        daily_url=report_url,
        hub_url=hub_link,
        inline_img_cid=inline_cid,
        missing_reason=missing_reason,
        mode_weekly=mode_weekly,
        report_period=report_period,
    )

    text_fallback = f"CSK E-COMM {digest_type} Digest {report_period}\nReport: {report_url}\nHub: {hub_link}" + (f"\n{missing_reason}" if missing_reason else "")

    send_email_mixed_with_inline_image(
        host=smtp_host,
        port=smtp_port,
        user=smtp_user,
        password=smtp_pass,
        to_list=to_list,
        subject=subject,
        text_fallback=text_fallback,
        html_body=html_body,
        inline_png_cid=inline_cid,
        inline_png_bytes=png_bytes if png_bytes else None,
        attachments=attachments,
    )

    print(f"[OK] Sent email to: {', '.join(to_list)}")
    print(f"[INFO] HTML: {html_path} -> {'attached' if html_report else 'missing'}")
    print(f"[INFO] PNG: {png_path} -> {'inline+attached' if png_bytes else 'missing (optional)'}")


if __name__ == "__main__":
    main()
