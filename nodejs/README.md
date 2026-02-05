# Trimis Node.js SDK

Official Node.js SDK for [Trimis.ro](https://trimis.ro) - Send emails, push notifications, and chat messages with ease.

## Installation

```bash
npm install trimis-node
```

## Quick Start

```javascript
const TrimisClient = require('trimis-node');

const client = new TrimisClient('YOUR_API_KEY');

// Send an email
const result = await client.email().send({
    to: 'recipient@example.com',
    from: 'sender@yourdomain.com',
    subject: 'Hello!',
    html: '<h1>Hello World</h1>',
    text: 'Hello World'
});

if (result.success) {
    console.log('Email sent!', result.data);
} else {
    console.error('Error:', result.error);
}
```

## Email API

```javascript
// Send email
await client.email().send({
    to: 'user@example.com',
    from: 'noreply@yourdomain.com',
    subject: 'Welcome!',
    html: '<h1>Welcome</h1>',
    text: 'Welcome',
    track_opens: true,
    track_clicks: true
});

// Send bulk emails
const results = await client.email().sendBulk([
    { to: 'user1@example.com', from: 'sender@domain.com', subject: 'Hi', html: '<p>Hi</p>' },
    { to: 'user2@example.com', from: 'sender@domain.com', subject: 'Hi', html: '<p>Hi</p>' }
]);
```

## Notification Hub API

```javascript
// Send notification with template
await client.notifications().send({
    to: 'user@example.com',
    from: 'noreply@yourdomain.com',
    template: 'welcome_email',
    variables: {
        name: 'John Doe',
        activation_link: 'https://app.com/activate?token=abc123'
    }
});

// Get notification status
const notification = await client.notifications().get('notif_123');

// List notifications
const notifications = await client.notifications().list({
    page: 1,
    per_page: 50
});
```

## Push Notifications API

```javascript
// Get VAPID key
const { data } = await client.push().getVapidKey();

// Subscribe user
await client.push().subscribe({
    user_id: 'user123',
    platform: 'web',
    subscription: {
        endpoint: 'https://fcm.googleapis.com/...',
        keys: {
            p256dh: '...',
            auth: '...'
        }
    }
});

// Send push notification
await client.push().send({
    user_ids: ['user123', 'user456'],
    title: 'New Message',
    body: 'You have a new message',
    url: 'https://app.com/messages'
});
```

## Chat API

```javascript
// Create conversation
const conversation = await client.chat().createConversation({
    type: 'direct',
    participants: [
        { user_id: 'user1', name: 'Alice' },
        { user_id: 'user2', name: 'Bob' }
    ]
});

// Send message
await client.chat().sendMessage(conversation.data.conversation_id, {
    sender_id: 'user1',
    content: 'Hello!'
});

// Get messages
const messages = await client.chat().getMessages(conversation.data.conversation_id);

// Mark as read
await client.chat().markAsRead('msg_123', 'user2');
```

## Error Handling

```javascript
const result = await client.email().send({...});

if (!result.success) {
    console.error('Error:', result.error);
    console.error('Status:', result.status);
}
```

## License

MIT

## Links

- [Documentation](https://trimis.ro/docs)
- [GitHub Repository](https://github.com/trimis-ro/trimis-node)
- [Website](https://trimis.ro)
