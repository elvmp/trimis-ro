<?php

namespace Trimis;

class TrimisClient
{
    private $apiKey;
    private $baseURL;
    private $timeout;

    public function __construct($apiKey, $options = [])
    {
        $this->apiKey = $apiKey;
        $this->baseURL = $options['baseURL'] ?? 'https://trimis.ro';
        $this->timeout = $options['timeout'] ?? 10;
    }

    private function request($method, $endpoint, $data = null)
    {
        $url = $this->baseURL . $endpoint;
        
        $ch = curl_init($url);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
        curl_setopt($ch, CURLOPT_TIMEOUT, $this->timeout);
        curl_setopt($ch, CURLOPT_HTTPHEADER, [
            'Authorization: Bearer ' . $this->apiKey,
            'Content-Type: application/json'
        ]);

        if ($method === 'POST') {
            curl_setopt($ch, CURLOPT_POST, true);
            if ($data) {
                curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
            }
        } elseif ($method === 'DELETE') {
            curl_setopt($ch, CURLOPT_CUSTOMREQUEST, 'DELETE');
        }

        $response = curl_exec($ch);
        $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        $error = curl_error($ch);
        curl_close($ch);

        if ($error) {
            return [
                'success' => false,
                'error' => 'Network error: ' . $error
            ];
        }

        $responseData = json_decode($response, true);

        if ($httpCode >= 200 && $httpCode < 300) {
            return [
                'success' => true,
                'data' => $responseData
            ];
        }

        return [
            'success' => false,
            'error' => $responseData['error'] ?? 'Unknown error',
            'status' => $httpCode
        ];
    }

    // Email API
    public function sendEmail($to, $from, $subject, $html = null, $text = null, $trackOpens = true, $trackClicks = true)
    {
        $data = [
            'to' => $to,
            'from' => $from,
            'subject' => $subject,
            'track_opens' => $trackOpens,
            'track_clicks' => $trackClicks
        ];

        if ($html) {
            $data['html'] = $html;
        }
        if ($text) {
            $data['text'] = $text;
        }

        return $this->request('POST', '/api/send.php', $data);
    }

    // Notification Hub API
    public function sendNotification($to, $from, $template, $variables = [], $channel = 'email')
    {
        return $this->request('POST', '/api/v1/notifications/send', [
            'to' => $to,
            'from' => $from,
            'template' => $template,
            'variables' => $variables,
            'channel' => $channel
        ]);
    }

    public function getNotification($notificationId)
    {
        return $this->request('GET', '/api/v1/notifications/' . $notificationId);
    }

    // Push Notifications API
    public function getVapidKey()
    {
        return $this->request('GET', '/api/v1/push/vapid-key');
    }

    public function subscribePush($userId, $platform, $options = [])
    {
        $data = [
            'user_id' => $userId,
            'platform' => $platform
        ];

        if ($platform === 'web' && isset($options['subscription'])) {
            $data['subscription'] = $options['subscription'];
        } elseif ($platform === 'android' && isset($options['fcm_token'])) {
            $data['fcm_token'] = $options['fcm_token'];
        } elseif ($platform === 'ios' && isset($options['apns_token'])) {
            $data['apns_token'] = $options['apns_token'];
        }

        return $this->request('POST', '/api/v1/push/subscribe', $data);
    }

    public function sendPush($userIds, $title, $body, $url = null, $icon = null)
    {
        $data = [
            'user_ids' => $userIds,
            'title' => $title,
            'body' => $body
        ];

        if ($url) {
            $data['url'] = $url;
        }
        if ($icon) {
            $data['icon'] = $icon;
        }

        return $this->request('POST', '/api/v1/push/send', $data);
    }

    // Chat API
    public function createConversation($type = 'direct', $participants = [], $name = null)
    {
        $data = [
            'type' => $type,
            'participants' => $participants
        ];

        if ($name) {
            $data['name'] = $name;
        }

        return $this->request('POST', '/api/v1/chat/conversations', $data);
    }

    public function sendMessage($conversationId, $senderId, $content, $contentType = 'text')
    {
        return $this->request('POST', '/api/v1/chat/conversations/' . $conversationId . '/messages', [
            'sender_id' => $senderId,
            'content' => $content,
            'content_type' => $contentType
        ]);
    }

    public function getMessages($conversationId, $limit = 50)
    {
        return $this->request('GET', '/api/v1/chat/conversations/' . $conversationId . '/messages?limit=' . $limit);
    }

    public function markMessageRead($messageId, $userId)
    {
        return $this->request('POST', '/api/v1/chat/messages/' . $messageId . '/read', [
            'user_id' => $userId
        ]);
    }
}
