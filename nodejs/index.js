const axios = require('axios');

class TrimisClient {
    constructor(apiKey, options = {}) {
        this.apiKey = apiKey;
        this.baseURL = options.baseURL || 'https://trimis.ro';
        this.timeout = options.timeout || 10000;
    }

    _request(method, endpoint, data = null) {
        const config = {
            method,
            url: `${this.baseURL}${endpoint}`,
            headers: {
                'Authorization': `Bearer ${this.apiKey}`,
                'Content-Type': 'application/json'
            },
            timeout: this.timeout
        };

        if (data) {
            config.data = data;
        }

        return axios(config)
            .then(response => ({ success: true, data: response.data }))
            .catch(error => ({
                success: false,
                error: error.response?.data?.error || error.message,
                status: error.response?.status
            }));
    }

    // Email API
    email() {
        return {
            send: (params) => {
                return this._request('POST', '/api/send.php', {
                    to: params.to,
                    from: params.from,
                    subject: params.subject,
                    html: params.html,
                    text: params.text,
                    track_opens: params.track_opens !== false,
                    track_clicks: params.track_clicks !== false
                });
            },

            sendBulk: (emails) => {
                return Promise.allSettled(
                    emails.map(email => this.email().send(email))
                );
            }
        };
    }

    // Notification Hub API
    notifications() {
        return {
            send: (params) => {
                return this._request('POST', '/api/v1/notifications/send', {
                    to: params.to,
                    from: params.from,
                    template: params.template,
                    variables: params.variables || {},
                    channel: params.channel || 'email'
                });
            },

            get: (notificationId) => {
                return this._request('GET', `/api/v1/notifications/${notificationId}`);
            },

            list: (params = {}) => {
                const query = new URLSearchParams(params).toString();
                return this._request('GET', `/api/v1/notifications?${query}`);
            }
        };
    }

    // Push Notifications API
    push() {
        return {
            getVapidKey: () => {
                return this._request('GET', '/api/v1/push/vapid-key');
            },

            subscribe: (params) => {
                return this._request('POST', '/api/v1/push/subscribe', {
                    user_id: params.user_id,
                    platform: params.platform,
                    subscription: params.subscription,
                    fcm_token: params.fcm_token,
                    apns_token: params.apns_token
                });
            },

            unsubscribe: (userId, platform = null) => {
                const url = platform 
                    ? `/api/v1/push/subscribe/${userId}?platform=${platform}`
                    : `/api/v1/push/subscribe/${userId}`;
                return this._request('DELETE', url);
            },

            send: (params) => {
                return this._request('POST', '/api/v1/push/send', {
                    user_ids: params.user_ids,
                    title: params.title,
                    body: params.body,
                    url: params.url,
                    icon: params.icon,
                    image: params.image,
                    data: params.data
                });
            },

            listSubscriptions: (params = {}) => {
                const query = new URLSearchParams(params).toString();
                return this._request('GET', `/api/v1/push/subscriptions?${query}`);
            }
        };
    }

    // Chat API
    chat() {
        return {
            createConversation: (params) => {
                return this._request('POST', '/api/v1/chat/conversations', {
                    type: params.type || 'direct',
                    name: params.name,
                    participants: params.participants
                });
            },

            listConversations: (params = {}) => {
                const query = new URLSearchParams(params).toString();
                return this._request('GET', `/api/v1/chat/conversations?${query}`);
            },

            getConversation: (conversationId) => {
                return this._request('GET', `/api/v1/chat/conversations/${conversationId}`);
            },

            sendMessage: (conversationId, params) => {
                return this._request('POST', `/api/v1/chat/conversations/${conversationId}/messages`, {
                    sender_id: params.sender_id,
                    content: params.content,
                    content_type: params.content_type || 'text',
                    reply_to: params.reply_to
                });
            },

            getMessages: (conversationId, params = {}) => {
                const query = new URLSearchParams(params).toString();
                return this._request('GET', `/api/v1/chat/conversations/${conversationId}/messages?${query}`);
            },

            markAsRead: (messageId, userId) => {
                return this._request('POST', `/api/v1/chat/messages/${messageId}/read`, {
                    user_id: userId
                });
            },

            addParticipant: (conversationId, params) => {
                return this._request('POST', `/api/v1/chat/conversations/${conversationId}/participants`, {
                    user_id: params.user_id,
                    name: params.name,
                    avatar_url: params.avatar_url,
                    role: params.role || 'member'
                });
            },

            removeParticipant: (conversationId, userId) => {
                return this._request('DELETE', `/api/v1/chat/conversations/${conversationId}/participants/${userId}`);
            },

            getUsage: (month = null) => {
                const url = month 
                    ? `/api/v1/chat/usage?month=${month}`
                    : '/api/v1/chat/usage';
                return this._request('GET', url);
            }
        };
    }
}

module.exports = TrimisClient;
