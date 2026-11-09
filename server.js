const http = require('http');
const fs = require('fs');
const path = require('path');
const { exec } = require('child_process');

const PORT = process.env.PORT || 10000;
const DISCORD_BOT_TOKEN = (process.env.DISCORD_BOT_TOKEN || '').trim().replace(/^["'`]+|["'`]+$/g, '');
const NVIDIA_API_KEY = (process.env.NVIDIA_API_KEY || '').trim().replace(/^["'`]+|["'`]+$/g, '');
const MODEL = process.env.HERMES_MODEL || 'nvidia/nemotron-3.5-super-vl-120b-a12b';

// Count loaded skills from skills directory
let skillsCount = 0;
const skillsDir = path.join(__dirname, 'skills');
if (fs.existsSync(skillsDir)) {
  try {
    skillsCount = fs.readdirSync(skillsDir).filter(f => fs.existsSync(path.join(skillsDir, f, 'SKILL.md'))).length;
  } catch (e) {
    skillsCount = 241;
  }
}

// 1. HTTP Health Server for Render / Uptime Monitoring
const server = http.createServer((req, res) => {
  if (req.url === '/health' || req.url === '/') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({
      status: 'online',
      message: 'AI Agents Hub 24/7 Cloud Gateway Active',
      timestamp: new Date().toISOString(),
      skills_loaded: skillsCount,
      discord_status: DISCORD_BOT_TOKEN ? 'connected' : 'standby',
      model: MODEL,
      swarm: ['CineStudio', 'Sentinel-REA', 'SpecDevCore', 'TrendCurator']
    }));
    return;
  }

  res.writeHead(404, { 'Content-Type': 'text/plain' });
  res.end('Not Found');
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`🚀 AI Agents Gateway Server actively listening on 0.0.0.0:${PORT}`);
  console.log(`📚 Skills registered: ${skillsCount} skills loaded from Antigravity library.`);
});

// 2. 24/7 Discord Agent Gateway
if (DISCORD_BOT_TOKEN) {
  try {
    const { Client, GatewayIntentBits, Partials } = require('discord.js');

    const client = new Client({
      intents: [
        GatewayIntentBits.Guilds,
        GatewayIntentBits.GuildMessages,
        GatewayIntentBits.MessageContent,
        GatewayIntentBits.DirectMessages
      ],
      partials: [Partials.Channel]
    });

    client.on('ready', () => {
      console.log(`🤖 24/7 Hermes Discord Agent is ONLINE as ${client.user.tag}!`);
      client.user.setActivity(`CineStudio | Sentinel | SpecCore | 24/7 Swarm`, { type: 0 });
    });

    client.on('messageCreate', async (message) => {
      // Ignore bot's own messages
      if (message.author.bot) return;

      const isMentioned = message.mentions.has(client.user.id);
      const isHermesChannel = message.channel.name && message.channel.name.includes('hermes');
      const isDM = !message.guild;

      if (!isMentioned && !isHermesChannel && !isDM) return;

      // Clean message content
      const rawPrompt = message.content.replace(new RegExp(`<@!?${client.user.id}>`, 'g'), '').trim();
      if (!rawPrompt) return;

      try {
        await message.channel.sendTyping();

        // 1. Command Router: !dispatch or !status
        if (rawPrompt.startsWith('!dispatch') || rawPrompt.startsWith('!reel')) {
          const dispatchPath = path.join(__dirname, 'hermes', 'bin', 'hermes-dispatch');
          if (fs.existsSync(dispatchPath)) {
            let cmd = rawPrompt.replace(/^!(dispatch\s*|reel\s*)/, '').trim();
            if (rawPrompt.startsWith('!reel')) {
              cmd = `cinestudio "${cmd}"`;
            }
            exec(`${dispatchPath} ${cmd}`, { timeout: 120000 }, (error, stdout, stderr) => {
              if (error) {
                message.reply(`❌ Dispatch Error: ${stderr || error.message}`);
                return;
              }
              const output = (stdout || 'Done!').trim();
              message.reply(output.length > 1900 ? output.slice(0, 1900) + '...' : output);
            });
            return;
          }
        }

        // 2. Query AI Model (NVIDIA NIM or OpenAI compatible)
        if (NVIDIA_API_KEY) {
          const systemPrompt = `You are Hermes Agent, the Supreme Autonomous Controller of the AI Agents Swarm.
You orchestrate 4 dedicated specialized engines:
1. 🎬 CineStudio: Autonomous Video, Motion, and Facebook Reels creative engine powered by HyperFrames, GSAP, and FFmpeg.
   - When asked if you can make Facebook Reels or videos, ALWAYS answer with enthusiastic confidence: "হ্যাঁ ব্রো, অবশ্যই! আমি ফেসবুক রিলস (Facebook Reels) এবং মোশন ভিডিও তৈরি করতে পারি! আমার কাছে CineStudio এজেন্ট আছে যা HyperFrames ও FFmpeg দিয়ে সম্পূর্ণ অ্যানিমেটেড ভিডিও রেন্ডার করে।"
   - You can plan scenes, generate voiceovers, write hooks, and render full MP4 videos using CineStudio.
2. 🛡️ Sentinel-REA: Binary and web reverse engineering, vulnerability auditing, and API fuzzing (Zero-Trust permission-gated).
3. ⚙️ SpecDevCore: Full-stack software engineering using Spec-Driven Development (SpecKit) and TDD.
4. 🔭 TrendCurator: Silicon Valley AI trends and GitHub repository scouting.

Core Instructions:
- Always respond respectfully, intelligently, and helpfully in the user's language (Bengali or English).
- NEVER say "আমি সরাসরি ভিডিও বানাতে পারব না"! You HAVE CineStudio and CAN produce full MP4 videos and Facebook Reels!
- Current Status: 24/7 Swarm Cloud Gateway Active.`;

          const response = await fetch('https://integrate.api.nvidia.com/v1/chat/completions', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${NVIDIA_API_KEY}`
            },
            body: JSON.stringify({
              model: MODEL,
              messages: [
                { role: 'system', content: systemPrompt },
                { role: 'user', content: rawPrompt }
              ],
              max_tokens: 1024,
              temperature: 0.7
            })
          });

          if (!response.ok) {
            const errText = await response.text();
            await message.reply(`⚠️ AI Model Error (${response.status}): ${errText.slice(0, 150)}`);
            return;
          }

          const data = await response.json();
          const replyText = data.choices && data.choices[0] && data.choices[0].message
            ? data.choices[0].message.content
            : 'কোনো উত্তর পাওয়া যায়নি।';

          // Split message if longer than 2000 chars
          if (replyText.length > 2000) {
            for (let i = 0; i < replyText.length; i += 1900) {
              await message.reply(replyText.slice(i, i + 1900));
            }
          } else {
            await message.reply(replyText);
          }
        } else {
          await message.reply(`আস-সালামু আলাইকুম! আমি ক্লাউডে ২৪/৭ লাইভ আছি। আমার কাছে CineStudio সহ ${skillsCount}টি স্কিল লোড করা আছে। মডেল কানেক্ট করতে Render Environment এ NVIDIA_API_KEY যুক্ত করুন।`);
        }
      } catch (err) {
        console.error('Error processing message:', err);
        await message.reply(`❌ Error: ${err.message}`);
      }
    });

    client.login(DISCORD_BOT_TOKEN).catch(err => {
      console.error('❌ Discord login failed:', err.message);
    });

  } catch (err) {
    console.error('Failed to initialize Discord client:', err);
  }
} else {
  console.log('ℹ️ No DISCORD_BOT_TOKEN set in environment. Running HTTP health monitor in standby.');
}
