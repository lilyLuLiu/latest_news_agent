# latest news agent
不想错过最新的科技资讯，却懒得去看？每周/天定时发送最新科技资讯到你到邮箱。


#### build image
`docker build -t my_news_agent:v1 .`
#### deploy container
```shell
docker run -itd \
 --name my-agent \
 -e LLM_BASE_URL="https://api.deepseek.com" \  # The base url of LLM
 -e OPENAI_API_KEY="**********" \              # API key of LLM
 -e LLM_MODEL="deepseek/deepseek-v4-flash" \   # model name  
 -e AGENTSCOUT_DELIVERY="qqmail" \
 -e QQ_MAIL="*****" \                          # your QQ mail address
 -e QQ_PASS="********" \                       # your QQ mail SMTP key
 -e REVEIVER_MAIL="*******" \                  # mail address to recieve the latest news
 -p 8000:8000 \
 my_news_agent:v1 
```
#### scheduled task to send latest news 
- 每周日2:50发送github trend最新仓库和总结:

```
crontab -e 
50 2 * * 0 curl -m 300 -X POST -H "Content-Type: application/json" -d '{"user_id":"user123","session_id":"session456", "app_name": "news", "new_message":{"role":"user","parts":[{"text":"github news发送到我的邮箱"}]}}' "http://127.0.0.1:8000/run_sse" >> /home/$USER/log/news_cron.log 2>&1
```
![github trend news](assets/github_trend.png)
- 每天8:00发送hack news最热门话题
```
50 2 * * 0 curl -m 300 -X POST -H "Content-Type: application/json" -d '{"user_id":"user123","session_id":"session456", "app_name": "news", "new_message":{"role":"user","parts":[{"text":"hack news发送到我的邮箱"}]}}' "http://127.0.0.1:8000/run_sse" >> /home/$USER/log/news_cron.log 2>&1
```
![hacker news mail](assets/hacker_news.png)