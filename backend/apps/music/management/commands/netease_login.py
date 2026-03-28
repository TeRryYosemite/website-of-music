"""
网易云音乐二维码登录管理命令
用法：python manage.py netease_login
扫码登录后自动保存 Cookie，后续 API 请求即可获取完整歌曲
"""
import time
import httpx
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand


# Cookie 保存路径
COOKIE_FILE = Path(settings.BASE_DIR) / 'netease_cookie.txt'


class Command(BaseCommand):
    help = '通过二维码登录网易云音乐，获取并保存 Cookie（解锁完整歌曲播放）'

    def handle(self, *args, **options):
        base = settings.NETEASE_API_BASE
        ts = lambda: int(time.time() * 1000)

        self.stdout.write(self.style.WARNING('\n🎵 网易云音乐二维码登录'))
        self.stdout.write('=' * 50)

        # ---- 步骤 1：获取二维码 Key ----
        try:
            resp = httpx.get(f'{base}/login/qr/key', params={'timestamp': ts()}, timeout=10)
            data = resp.json()
            key = data['data']['unikey']
            self.stdout.write(f'✅ 获取二维码 Key 成功')
        except Exception as e:
            self.stderr.write(self.style.ERROR(f'❌ 获取二维码 Key 失败：{e}'))
            self.stderr.write('请确保 NeteaseCloudMusicApi 服务正在运行（npx NeteaseCloudMusicApi@latest）')
            return

        # ---- 步骤 2：生成二维码 ----
        try:
            resp = httpx.get(f'{base}/login/qr/create', params={
                'key': key, 'qrimg': 'true', 'timestamp': ts()
            }, timeout=10)
            qr_data = resp.json()['data']
            qr_url = qr_data.get('qrurl', '')
            self.stdout.write(f'\n📱 请使用网易云音乐 App 扫描二维码登录：')
            self.stdout.write(self.style.SUCCESS(f'   二维码链接：{qr_url}'))
            self.stdout.write(f'\n   💡 提示：也可以在浏览器中打开 {base}/qrlogin.html 扫码')
            self.stdout.write(f'\n⏳ 等待扫码中...\n')
        except Exception as e:
            self.stderr.write(self.style.ERROR(f'❌ 生成二维码失败：{e}'))
            return

        # ---- 步骤 3：轮询检查登录状态 ----
        max_wait = 120  # 最多等待 120 秒
        start = time.time()

        while time.time() - start < max_wait:
            time.sleep(3)
            try:
                resp = httpx.get(f'{base}/login/qr/check', params={
                    'key': key, 'timestamp': ts()
                }, timeout=10)
                result = resp.json()
                code = result.get('code')

                if code == 800:
                    self.stderr.write(self.style.ERROR('\n❌ 二维码已过期，请重新运行命令'))
                    return
                elif code == 801:
                    # 仍在等待扫码，不需要重复输出
                    pass
                elif code == 802:
                    self.stdout.write('📲 已扫码，请在手机上确认登录...')
                elif code == 803:
                    # 登录成功，提取 cookie
                    cookie = result.get('cookie', '')
                    if not cookie:
                        self.stderr.write(self.style.ERROR('❌ 登录成功但未获取到 Cookie'))
                        return

                    # 保存 cookie 到文件
                    COOKIE_FILE.write_text(cookie, encoding='utf-8')
                    self.stdout.write('')
                    self.stdout.write(self.style.SUCCESS('🎉 登录成功！'))
                    self.stdout.write(self.style.SUCCESS(f'   Cookie 已保存到：{COOKIE_FILE}'))
                    self.stdout.write('')
                    self.stdout.write('💡 现在重启 Django 服务即可听完整歌曲：')
                    self.stdout.write(self.style.WARNING('   python manage.py runserver 8000'))
                    return

            except Exception as e:
                self.stderr.write(f'⚠️ 检查登录状态出错：{e}，继续重试...')

        self.stderr.write(self.style.ERROR('\n❌ 等待超时（120秒），请重新运行命令'))
