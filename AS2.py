import os , random , aiohttp , asyncio , datetime , telethon
from telethon import TelegramClient, functions, events
from base64 import b64decode
from user_agent import generate_user_agent
import nltk
from nltk.corpus import wordnet as wn

nltk.download('wordnet')

unique_words = set()
def us():    
    for synset in wn.all_synsets():
        for lemma in synset.lemmas():
            word = lemma.name().replace('_', ' ')
            
            if word not in unique_words:
                unique_words.add(word)
                
                return word
                
a = "qwertyuiopassdfghjklzxcvbnm"
a1 = "qwertyuiopassdfghjklzxcvbnm"
a2 = "qwertyuiopassdfghjklzxcvbnm"
c1 = "1234567890"
c4 = "123456789"
c2 = "8"
c3 = "qwertyuiopassdfghjklzxcvbnm1234567890"

trys = 0

banned = set()

if os.path.exists("banned.txt"):
    with open("banned.txt", "r") as file:
        banned.update(file.read().splitlines())

async def check_user(session, username):
    headers = {
    'User-Agent': generate_user_agent(),
    'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    'cache-control': "max-age=0",
    'sec-ch-ua': "\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"",
    'sec-ch-ua-mobile': "?1",
    'sec-ch-ua-platform': "\"Android\"",
    'upgrade-insecure-requests': "1",
    'sec-fetch-site': "none",
    'sec-fetch-mode': "navigate",
    'sec-fetch-user': "?1",
    'sec-fetch-dest': "document",
    'accept-language': "ar-IQ,ar;q=0.9,en-US;q=0.8,en;q=0.7",
    'Cookie': "stel_ssid=f2bea1d7b795e11a7e_4851103426933082246; stel_dt=-180"
}
    try:
        async with session.get(f"https://fragment.com/username/{username}",headers=headers) as response:
            text = await response.text()
            if '<span class="tm-section-header-status tm-status-taken">Taken</span>' in text:
                print(f"Taken username: {username}")
                return False
            elif '<span class="tm-section-header-status tm-status-unavail">Sold</span>' in text or '<span class="tm-section-header-status tm-status-avail">On auction</span>' in text:
                banned.add(username)
                with open("banned.txt", "a") as file:
                    file.write(username + "\n")
                print(f"NFT  username: {username}")
                return False
            elif '<div class="table-cell-status-thin thin-only tm-status-unavail">Unavailable</div>' in text:
                return True
            else:
                return False
    except Exception as e:
        print(e)
        return False

def gen_user(choice):
    if choice == "ثلاثي":  # ثلاثي
        c = random.choices(a)
        d = random.choices(b)
        s = random.choices(p)
        f = [c[0], "_", d[0], "_", s[0]]
        username = "".join(f)
    elif choice == "سداسي": # سداسي
        c = random.choices(a)
        d = random.choices(b)
        
        k1 = [c[0], c[0], c[0], c[0], c[0], d[0]]
        k2 = [d[0], c[0], c[0], c[0], c[0], c[0]]
        k3 = [c[0], d[0], c[0], c[0], c[0], c[0]]
        k4 = [c[0], c[0], d[0], c[0], c[0], c[0]]
        k5 = [c[0], c[0], c[0], d[0], c[0], c[0]]
        k6 = [c[0], c[0], c[0], c[0], d[0], c[0]]
        username = random.choice([k1,k2,k3,k4,k5,k6])
        username = "".join(username)
        
    elif choice == "abccc": # abccc
        c = random.choices(a)
        d = random.choices(m)
        s = random.choices(m)
        e = random.choices(a)
        x = random.choices(b)
        o = random.choices(b)
        
        k1 = [d[0], s[0], c[0], c[0], c[0]]
        k2 = [d[0], x[0], c[0], c[0], c[0]]
        k3 = [s[0], d[0], c[0], c[0], c[0]]
        k4 = [c[0], x[0], x[0], x[0], e[0]]
        k5 = [c[0], e[0], e[0], e[0], d[0]]
        k6 = [c[0], x[0], x[0], x[0], o[0]]
        k7 = [c[0], x[0], x[0], x[0], x[0], o[0]]
        k8 = [c[0], x[0], x[0], x[0], x[0], e[0]]
        username = random.choice([k1,k2,k3,k4,k5,k6,k7,k8])
        username = "".join(username)
        
    elif choice == "abbbc": # abbbc,abccc
        c = random.choices(a)
        d = random.choices(a1)
        s = random.choices(a)
        x = random.choices(a1)
        
        k1 = [c[0], d[0], d[0], d[0], x[0]]
        k2 = [d[0], x[0], x[0], x[0], c[0]]
        username = random.choice([k1,k2])
        username = "".join(username)
        
    elif choice == "ss": # sd123
        c = random.choices(a)
        p = random.choices(a)
        d = random.choices(b)
        s = random.choices(d)
        x = random.choices(s)
        
        k1 = [c[0], p[0], d[0], s[0], x[0]]
        k2 = [p[0], c[0], s[0], x[0], d[0]]
        username = random.choice([k1,k2])
        username = "".join(username)
        
    if choice == "abc":  # abc
        c = random.choices(a)
        d = random.choices(a)
        s = random.choices(a)
        f = [c[0], d[0], s[0], c[0], d[0], s[0]]
        username = "".join(f)
        
    elif choice == "حرفين_سداسي": #  aaa0000
        k = random.choices(a1)
        n = random.choices(c1)
        
        k1 = [k[0], k[0], k[0], n[0], n[0], n[0], n[0]]
        k2 = [k[0], k[0], k[0], k[0], n[0], n[0], n[0]]
        k3 = [k[0], k[0], n[0], n[0], n[0], n[0], n[0]]
        
        username = random.choice([k1,k2,k3])
        username = "".join(username)

    elif choice == "ثلاثي_بوت": # بوتات ثلاثي
        c = random.choices(p)
        d = random.choices(a)
        s = random.choices(p)
        f = [d[0], c[0], s[0]]
        username = "".join(f)
        username = username + "bot"
    elif choice == "شبه_خماسي_حرفين": # خماسي مال فقرة
        k = random.choices(a)
        c = random.choices(c3)
        n = random.choices(c1)
        z = random.choices(c2)
        g = random.choices(a1)
        
        k1 = [k[0], g[0], n[0], n[0], n[0], n[0]]
        k2 = [g[0], k[0], c[0], c[0], c[0], c[0]]
        k3 = [k[0], c[0], n[0], n[0], n[0], n[0]]
        k4 = [k[0], g[0], z[0], z[0], z[0], z[0], z[0]]
        k5 = [g[0], c[0], z[0], z[0], z[0], z[0]]
        username = random.choice([k1,k2,k3,k4,k5])
        username = "".join(username)
    elif choice == "شبه_سداسي_حرفين": # سداسي مال فقرة
        k = random.choices(a)
        c = random.choices(b)
        n = random.choices(b)
        z = random.choices(p)
        g = random.choices(c3)
        
        k1 = [k[0], k[0], k[0], k[0], c[0], n[0]]
        k2 = [k[0], k[0], k[0], k[0], c[0], n[0]]
        k3 = [k[0], k[0], k[0], k[0], c[0], n[0]]
        k4 = [k[0], k[0], k[0], k[0], c[0], n[0]]
        k5 = [k[0], k[0], k[0], k[0], c[0], n[0]]
        username = random.choice([k1,k2,k3,k4,k5])
        username = "".join(username)
    elif choice == "سداسي_ارقام": #سداسي نهاية ارقام
        k = random.choices(a)
        c = random.choices(p)
        n = random.choices(b)               
        username = k + c + n + n + n + n
        username = "".join(username)
        
    elif choice == "a8888a": #سداسي نهاية ارقام
        k = random.choices(a)
        c = random.choices(c2)
        n = random.choices(a1)               
        username = k + c + c + c + c + n
        username = "".join(username)
       
    elif choice == "سباعيي": # سباعي حرفين
        k = random.choices(a)
        n = random.choices(b)
        c = random.choices(p)
        
        k1 = [k[0], n[0], n[0], n[0], n[0], k[0], k[0]]
        k2 = [k[0], k[0], n[0], n[0], n[0], k[0], k[0]]
        k3 = [k[0], c[0], c[0], c[0], c[0], c[0], k[0]]
        k4 = [k[0], k[0], k[0], c[0], c[0], c[0], c[0]]
        k5 = [k[0], k[0], k[0], k[0], n[0], n[0], n[0]]
        
        username = random.choice([k1,k2,k3,k4,k5])
        username = "".join(username)
        
    elif choice == "سباعي_حرفين": # سباعي حرفين
        k = random.choices(a)
        n = random.choices(b)
        
        k1 = [k[0], k[0], k[0], k[0], n[0], k[0], k[0]]
        k2 = [k[0], k[0], n[0], n[0], k[0], k[0], k[0]]
        k3 = [k[0], n[0], k[0], k[0], n[0], k[0], k[0]]
        k4 = [k[0], k[0], n[0], k[0], k[0], n[0], k[0]]
        k5 = [k[0], n[0], k[0], n[0], k[0], k[0], k[0]]
        
        username = random.choice([k1,k2,k3,k4,k5])
        username = "".join(username)
    
    elif choice == "ثماني_حرف": # ثماني حرف
        c = random.choices(a)
        d = random.choices(b)
        
        k1 = [c[0], c[0], c[0], c[0], c[0], d[0], c[0], c[0]]
        k2 = [d[0], c[0], c[0], c[0], c[0], c[0], c[0], c[0]]
        k3 = [c[0], d[0], c[0], c[0], c[0], c[0], c[0], c[0]]
        k4 = [c[0], c[0], d[0], c[0], c[0], c[0], c[0], c[0]]
        k5 = [c[0], c[0], c[0], d[0], c[0], c[0], c[0], c[0]]
        k6 = [c[0], c[0], c[0], c[0], d[0], c[0], c[0], c[0]]
        k7 = [c[0], c[0], c[0], c[0], c[0], c[0], c[0], d[0]]
        k8 = [c[0], c[0], c[0], c[0], c[0], c[0], c[0], c[0], d[0]]
        username = random.choice([k1,k2,k3,k4,k5,k6,k7,k8])
        username = "".join(username)
    elif choice == "شبه_خماسي_ارقام": # id888
        c = random.choices(c1)
        d = random.choices(c1)
        s = random.choices(c1)
        f = [d[0], c[0] , s[0]]
        username = "".join(f)  
        username = "tdkf" + username
        
    elif choice == "kefu": # kefu_s
        c = random.choices(c4)
        d = random.choices(c1)
        s = random.choices(c1)
        f = [c[0], d[0], s[0]]
        username = "".join(f)  
        username = "tdyp" + username
        
    elif choice == "zhcn": # zhcn12
        c = random.choices(a)
        d = random.choices(q)
        f1 = [c[0], d[0], d[0]]
        f1 = [d[0], d[0], c[0]]
        username = "".join(f1)  
        username = "zh_cn" + username
        
    elif choice == "pay": # pay8a 
        c = random.choices(p)
        d = random.choices(p)
        f = [d[0], c[0]]
        username = "".join(f)  
        username = username + "pay"
        
    elif choice == "zh_cn": # zh_cn8a 
        c = random.choices(c1)
        s = random.choices(c1)
        d = random.choices(c1)
        b = random.choices(c1)
        f1 = [c[0], s[0]]
        f1 = [b[0], c[0], s[0]]
        username = "".join(f1)  
        username = "tdwz" + username
        
    elif choice == "vlp": # vlp98 
        c = random.choices(a1)
        s = random.choices(c1)
        b = random.choices(a)
        d = random.choices(c3)       
        f1 = [c[0], b[0]]
        f1 = [d[0], c[0]]
        username = "".join(f1)  
        username = username + "pay"
        
    elif choice == "hwtb": # hwtb2o0
        e = random.choices(c1)
        d = random.choices(c1)
        s = random.choices(c1)
        f1 = [e[0], d[0]]
        username = "".join(f1)  
        username = "tdkfc" + username
        
    elif choice == "trx": # trx988
        c = random.choices(a)
        d = random.choices(c3)
        b = random.choices(a)
        k = random.choices(a1)
        f1 = [c[0], k[0]]
        f1 = [b[0], d[0]]
        username = "".join(f1)  
        username = "trx" + username
        
    elif choice == "usdt": # usdt888
        c = random.choices(a1)
        d = random.choices(a)
        f = [d[0], c[0]]
        username = "".join(f)  
        username = "trx" + username
       
    elif choice == "تجربه": #تجربه 
        k = random.choices(a)
        c = random.choices(p)
        n = random.choices(p)
        z = random.choices(p)
        g = random.choices(a)
        
        k1 = [k[0], g[0], n[0], n[0], n[0]]
        k2 = [k[0], c[0], z[0], z[0], z[0]]
        k3 = [k[0], k[0], k[0], n[0], c[0]]
        k4 = [k[0], z[0], z[0], z[0], g[0]]
        k5 = [k[0], n[0], n[0], n[0], c[0]]
        k6 = [k[0], c[0], z[0], n[0], c[0]]
        k7= [k[0], c[0], z[0], n[0], g[0]]

        username = random.choice([k1,k2,k3,k4,k5,k6,k7])
        username = "".join(username)
        
    elif choice == "شبه_رباعي": # aab_b
        pattern = random.choice(['ab_ab', 'aa_bb', 'aab_b', 'aba_b', 'a_aba', 'a_abb'])   
        c = random.choice(a)
        d = random.choice(p)            
        username = pattern.replace('a', c).replace('b', d)
        
    elif choice == "ab123": # ab123
        pattern = random.choice(['ab521', 'ab123', 'ab678', 'ab789'])   
        c = random.choice(a)
        d = random.choice(a1)
        s = random.choice(a2)
        username = pattern.replace('a', c).replace('b', d)
    
    elif choice == "تيست": #تيست
        k = random.choices(a)
        c = random.choices(p)
        n = random.choices(b)               
        username = k + c + n + n + n + n + c + n
    elif choice == "خماسي":
        letters = 'abcdefghijklmnopqrstuvwxyz'
        pair = random.sample([ch for ch in letters if ch != 'x'], 2)
        positions = ['x', 'x', 'x']
        index = random.randint(0, 3)
        positions.insert(index, ''.join(pair))
        username = ''.join(positions)
               
    elif choice == "معاني":
        username = China()
        
    if username in banned:
        return gen_user(choice)
    
    return username

async def hunterusername(app, event, choice):
    global trys
    async with aiohttp.ClientSession() as session:
        await event.edit("**✥ تم بدء الصيد بنجاح 🔥**\n**✥ لمتابعة الصيد ارسل **(`.حالة الصيد` ) 🤴")
        trys = 0
        try:
            ch = await app(
                functions.channels.CreateChannelRequest(
                    title=" EMPTY .",
                    about="\n ₐ @G_5_G ₘ \n",
                )
            )
            ch = ch.updates[1].channel_id
        except Exception as e:
            print(e)
            return
        
        while True:
            trys += 1
            username = gen_user(choice)
            if await check_user(session, username):
                try:
                    await app(functions.channels.UpdateUsernameRequest(channel=ch, username=username))
                    
                    await asyncio.sleep(1)
                    
                    try:
                        print(True)
                        me = await app.get_me()
                        phone = me.phone
                        await app.send_file(
                            await app.get_entity(ch),
                            "https://t.me/W_l_5/5402",
                            caption=f"""
⤷ OK, I'M EMPTY 🦦. 
—— —— —— 
⤷ USER : ⥁ₐ @{username} ₘ⥀
⤷ 𝐂𝐥𝐢𝐜𝐤𝐬 : ⥁ₐ {trys} ₘ⥀
⤷ 𝐒𝐚𝐯𝐞: ⁀ 𝐂𝐡𝐚𝐧𝐧𝐞𝐥 ‿
—— —— ——
⤷ 𝐂𝐇 : empty • @LL1XX •
⤷ I'M : EMPTY • @G_5_G •
                            """,
                        )
                        await app.send_file(
                            "G_5_G",
                            "https://t.me/W_l_5/5402",
                            caption=f"""
⤷ OK, I'M EMPTY 🦦.
—— —— —— 
⤷ USER : ⥁ₐ @{username} ₘ⥀
⤷ 𝐂𝐥𝐢𝐜𝐤𝐬 : ⥁ₐ  {trys}  ₘ⥀
⤷ 𝐒𝐚𝐯𝐞: ⁀ 𝐂𝐡𝐚𝐧𝐧𝐞𝐥 ‿
—— —— ——
⤷ 𝐂𝐇 : EMPTY • @LL1XX •
⤷ I'M : EMPTY • @G_5_G •
                            """,
                        )
                    except:
                            print(True)
                    break
                except telethon.errors.FloodWaitError as e:
                        hours = e.seconds // 3600
                        minutes = (e.seconds % 3600) // 60
                        seconds = (e.seconds % 3600) % 60
                        await app.send_message(
                            event.chat_id,
                            f"""
**⌯ تبندت للأسف لمدة ❌ : **\n※ الساعات : `{hours}\n※ الدقائق : {minutes}\n※ الثواني : {seconds}` 
                            """,
                        )
                        await asyncio.sleep(e.seconds + 20)
                except telethon.errors.rpcerrorlist.UsernameInvalidError:
                    print("banned username: " + username)
                    banned.add(username)
                    with open("banned.txt", "a") as file:
                        file.write(username + "\n")
                except Exception as eee:
                    if "(caused by UpdateUsernameRequest)" in str(eee):
                        pass
                    elif "the username is already" in str(eee):
                        pass
                    elif "USERNAME_PURCHASE_AVAILABLE" in str(eee):
                        pass
                    else:
                        times = datetime.datetime.now().strftime("%I:%M:%S")
                        await app.send_message(
                            ch,f"""                         
OK 𝐍𝐞𝐰 𝐂𝐚𝐮𝐠??𝐭 𝐔𝐬𝐞𝐫𝐍𝐚𝐦𝐞  🐊
—— —— —— 
- 𝐔𝐬𝐞𝐫𝐍𝐚𝐦𝐞 : ❲ @{username} ❳
- 𝐓𝐢𝐦𝐞 : ❲ `{times}` ❳
—— —— —— 
⤷ 𝐓𝐡𝐞 EMPTY ❲ @G_5_G ❳
                            """
                        )
                    break              
#1
async def main():
    
    
    client = TelegramClient("+244944816192", b64decode("MjUzMjQ1ODE=").decode(), b64decode("MDhmZWVlNWVlYjZmYzBmMzFkNWYyZDIzYmIyYzMxZDA=").decode())
    
    await client.start(phone="+244944816192")
    await client.send_message('me',"""
<b>⥁ℳ ʰᵉˡˡᵒ ᶠʳᶤᵉᶰᵈ ᵗᵒ ᵏᶰᵒʷ ᵗʰᵉ ʷᵒʳᵏ ᵒᶠ ᵗʰᵉ ˢᵒᵘʳᶜᵉ ʰᵉʳᵉ  𝒜⥀🤖😶‍🌫️.</b>

—— —— —— 
<b>⌯ لـعـرض أوامـر الـصـيـد</b> ‹ <code>.م1</code> ›

<b>⌯ لـعـرض أوامـر الـحـسـاب </b>‹ <code>.م2</code> ›
—— —— ——
<blockquote>⤷ 𝐂?? : EMPTY • @LL1XX •</blockquote>
<blockquote>⤷ I'M : EMPTY • @G_5_G •</blockquote>
    """, parse_mode='HTML')
    @client.on(events.NewMessage)
    async def handler(event):
        global trys
        message_text = event.raw_text.strip()
        
        if message_text.startswith(".صيد"):
            try:
                choice = message_text.split()[1]  
                await hunterusername(client, event, choice)
            except IndexError:
                await event.reply("Error choice.")
        elif ".حالة الصيد" in message_text:
            await event.edit(f"**✥ الصيد وصل لـ **: `{trys}` 🔥")
        elif ".الاوامر" in message_text:
            await event.edit(f"""
<b>⥁ℳ ʰᵉˡˡᵒ ᶠʳᶤᵉᶰᵈ ᵗᵒ ᵏᶰᵒʷ ᵗʰᵉ ʷᵒʳᵏ ᵒᶠ ᵗʰᵉ ˢᵒᵘʳᶜᵉ ʰᵉʳᵉ  𝒜⥀🤖😶‍🌫️.</b>
    
—— —— —— 
<b>⌯ لـعـرض أوامـر الـصـيـد</b> ‹ <code>.م1</code> ›
    
<b>⌯ لـعـرض أوامـر الـحـسـاب</b> ‹ <code>.م2</code> ›
—— —— ——
<blockquote>⤷ <b>𝐂𝐇 : EMPTY • @LL1XX •</b></blockquote>
<blockquote>⤷ <b>I'M : EMPTY • @G_5_G •</b></blockquote>
    """, parse_mode='HTML')
        elif ".م1" in message_text:
            await event.edit(f"**أهلا بك هنا انواع الصيد  🤴**\n\n**↣ Hello** (`.صيد معاني`)\n**↣ a1111aa,aa111aa,abbbbbba,aaa1111,aaaa111** (`.صيد سباعيي`)\n**↣ A_B_C** (`.صيد ثلاثي`)\n**↣ ab123** (`.صيد ab123`)\n**↣ ss123** (`.صيد ss`)\n**↣ a8888a** (`.صيد a8888a`)\n**↣ hwtb2p1** (`.صيد hwtb`)\n**↣ vlp878** (`.صيد vlp2`)\n**↣ zhcna1** (`.صيد zhcn`)\n**↣ abccc'a8881'a777s'axxxz'a7ccc** (`.صيد abccc`)\n**↣ abbbc asssd'a777s** (`.صيد abbbc`)\n**↣ usdt** (`.صيد usdt`)\n**↣ abcabc** (`.صيد abc`)\n**↣ @zh_cns8** (`.صيد zh_cn`)\n**↣ ggggg5g** (`.صيد خماسي`)\n**↣ AAABAA** (`.صيد سداسي`)\n**↣ AABBAA** (`.صيد حرفين_سداسي`)\n**↣ ABCBOT** (`.صيد ثلاثي_بوت`)\n**↣ ABBBC** (`.صيد شبه_خماسي_حرفين`)\n**↣ AB1111** (`.صيد سداسي_ارقام`)\n**↣ ABAAAAB** (`.صيد سباعي_حرفين`)\n**↣ ABAAAAAA** (`.صيد ثماني_حرف`)\n**↣ ID888** (`.صيد شبه_خماسي_ارقام`)\n**↣ pay8a payas pay12** (`.صيد pay`)\n**↣ تجربه** (`.صيد تجربه`)\n**↣ kefu_s** (`.صيد kefu`)\n**↣ AAB_B** (`.صيد شبه_رباعي`)\n**↣ trx988** (`.صيد trx_ثلاث_ارقام`)\n**↣ xxxx81** (`.صيد شبه_سداسي_حرفين`)\n—— —— ——\n⤷  • @G_5_G ")
        elif ".م2" in message_text:
            await event.edit(f"**Here  اوامر الحساب . 🤖**\n\n—— —— ——\n⌯ لـعـرض حـالـة الـصـيـد ❲ `.حالة الصيد` ❳\n⌯ لـمعرفة حسابك محظور او لا ❲ `.حالة الحظر` ❳\n—— —— —— \n⤷ 𝐂 @LL1XX")
        elif ".حالة الحظر" in message_text:
            async with aiohttp.ClientSession() as session:
                sent = await event.edit("**⌯ يـتـم الـفـحـص يـرجـي الإنـتـظـار 🤴**") 
                if await check_user(session, "BOB9212345BOBBOB111BOB"):
                    await sent.edit("**✥ حالة الحساب : شغال ✅**")
                else:
                    await sent.edit("**✥ حالة الحساب : محظور ❌**")
            
    await client.run_until_disconnected()
if __name__ == "__main__":
    asyncio.run(main())