import argparse
import getpass


parser = argparse.ArgumentParser(
                    formatter_class=argparse.RawTextHelpFormatter,
                    prog='./get-coupon.py',
                    description='''Example:
python get-coupon.py -e "jeff@students.undip.ac.id" -p "jeff123" -l 1''',
                    epilog='- Raft, 2023')

locHelpText = '''location index (int):
1 - SA-MWA
2 - Student Center
3 - FPIK
4 - Imam Bardjo'''

parser.add_argument('-e', '--email' , type=str  , metavar='', help='email (students.undip.ac.id)')
parser.add_argument('-p', '--pw'    , type=str  , metavar='', help='password')
parser.add_argument('-l', '--loc'   , type=int  , metavar='', help=locHelpText)
parser.add_argument('-d', '--delay' , type=float, metavar='', help='form page refresh delay')
parser.add_argument('--no-offset'   , action='store_true'   , help='disable system time offset calculation')
parser.add_argument('--sentry'      , type=float, metavar='', help='activates sentry mode with determined time interval')
parser.add_argument('-s', '--save'  , action='store_true'   , help='save coupon as PNG image (experimental)')
parser.add_argument('-t', '--test'  , action='store_true'   , help='test program')
 
args = parser.parse_args()

email = args.email
pw = args.pw
locIndex = args.loc if not args.test else 1
delay = args.delay or 0
interval = args.sentry or 0

if not (email and pw and locIndex):
    print("[SYS] Incomplete argument, please complete the following:")

    if (not email):
        email = input("      Email    : ")

    if (not pw):
        pw = getpass.getpass(prompt="      Password : ")

    if (not locIndex):
        locIndex = int(input('''      Locations:
        1 - SA-MWA
        2 - Student Center
        3 - FPIK
        4 - Imam Bardjo
      Choose location (1-4): '''))
        
if (not args.no_offset):
    from helper.offsetCheck import offsetCheck
    oc = offsetCheck()

    # Adds system time offset with the user defined delay (s)
    delay += oc.getOffset()

print(f'[SYS] Total delay = {delay}')


# print('\033[93m' + '''
# =========================[WARNING]=========================
# Cek akurasi jam sistem melalui https://time.is/
# Jika jam terlalu cepat (ahead) tambah delay dengan flag -d

# Contoh   : "Your Clock is 0.5 seconds ahead."
# Perintah : python get-coupon.py -d 0.5 -[flag lain]

# Tekan CTRL+C untuk menghentikan bot (jika diperlukan).
# ===========================================================
# ''' + '\033[0m' )

from helper.helper import FoodTruckHelper

bot  = FoodTruckHelper(email, pw, locIndex, delay, interval)

bot.login()
bot.navigate()

if args.test:
    bot.getCouponTest()
    if args.save:
        print("[SYS] Coupon image can't be generated during test")
else:
    if args.sentry:
        bot.getCouponSentry()
    else:
        bot.getCoupon()
    if args.save:
        bot.getScreenshot()
