import requests
from datetime import datetime, timezone


class offsetCheck:
    '''
    Calculates the difference between current system time and the time obtained from API response.
    '''

    timeApi = 'http://worldtimeapi.org/api/timezone/Asia/Jakarta'
    targetKey = 'datetime'
    
    def getOffset(self):
        '''
        (System time) - (API time)
        - (+) ahead
        - (-) behind
        '''

        print('[SYS] Calculating system clock offset...')
        try:
            apiRes = requests.get(self.timeApi)

            apiTime = datetime.fromisoformat(apiRes.json()[self.targetKey])
            sysTime = datetime.now(timezone.utc)

            offset = round( (sysTime - apiTime).total_seconds(), 2)

            if (offset > 0):
                self.printColor('yellow', f"[SYS] Your system is {abs(offset)} seconds ahead.")
            elif (offset < 0):
                self.printColor('yellow', f"[SYS] Your system is {abs(offset)} seconds behind.")
            else:
                print("[SYS] Your system time is synchronized with the API.")

            return offset

        except requests.RequestException as e:
            self.printColor('yellow', '[WARNING] Unable to determine system clock offset. Error:\n' + e)
            return None
        except KeyError as e:
            self.printColor('yellow','[WARNING] Unable to determine system clock offset. Unexpected API response format.')
            return None
        except Exception as e:
            self.printColor('yellow','[Warning] An unexpected error occured:\n' + e)
            return None
    
    def printColor(self, col, txt):
        colors = {
            'red': '\033[91m',
            'green': '\033[92m',
            'yellow': '\033[93m'
        }
        print(f'{colors[col]}{txt}\033[0m')