# 一份还算实用的指南：用 PHP 验证 ActivityPub 的 RFC 9421 HTTP 签名

> 说明：本文为 AI 全文中译，仅供阅读参考，未人工逐句校订；代码块、链接与示例签名串保持原文。

如果你正在读这篇文章，多半已经为了解析和破译 Mastodon 及其他 Fediverse 服务器发来的新版 HTTP 签名撞了半天墙。

这是一份入门级、并且多少有些残缺的接受签名指南。里面肯定还有各种坑，但对我见过的真实签名它都能跑通。


好吧好吧，不用这么冲！下面是我的服务器收到一条真实签名后，我是怎么验证它的。这需要 PHP 8.4 或更高版本。

```php
$verified = openssl_verify(
	data:       '"@method": POST
"@target-uri": https://example.viii.fi/inbox
"content-digest": sha-256=:tFdB/ENGczHMlZMDb66pXoUi2d0OqH2iBHdnN/WV1mc=:
"@signature-params": ("@method" "@target-uri" "content-digest");created=1787780262;keyid="https://mastodon.social/users/Edent#main-key"',
	signature:  base64_decode( "sIfmNsM/Q8iG6AJlne1IkZVjQSVFDEYIPsnoSOXQY+W3Eb4+SOn9o4J5SQmFOP+Jecjf3ioFwUdsrFjAGkUUOHPvSbNWkGKtNuGm+C6r3aI3JBCFGPqX3ITgZYV76CF7JJJ5hPGaG8YH/XdmxVIeFfD3M39FQCncMyyq7xJJvwKKP1mzS5s1vNQie8hbQ9owRjtqvoWcmM9GEYCUHNcMPLjZc+CBrj8sfBbNTYgIFI4UtirOaRJvYymxXjmXuzeVYxQujMjAjgobxQ8QFv0zlYsHk+gS5EYyafpJG9zmfCFSoF9+ZwqKNADmuADbISD9LZIH/bmkPoNXhxaeFPqYog==" ),
	public_key: "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAsYMEs4waqk/6gaS+xn1T\nYygElTtNIFNkBcEdEBMaeoGVhyZiVKtSjJCS4z+X+394PKvcfSTcFILIt2GI2jOB\nHD0M2fFgxc8mmdSdCQkgEh9jF3bFI3kopDvzYf726iioYKlHXKpfPKvFt7EJgKH7\naCtS25NQkek3YUd6y3VBcT3R6Xhze9P3QNoZMIsFXklgXDKj+EllfbUqLf1vxt3s\nmD9ETxy2bJi9FheE0uY2WhARn49XAvwczM5Wzt+zqxVEtgpi5v2+ZZAVKhDnJkiC\nCCuI6hrSnKNIx/5mSlX0a0S5h5d03djrCkYsqmwelu01rhOXP2grsz4BXp0y2wrO\n3QIDAQAB\n-----END PUBLIC KEY-----\n",
	algorithm:  "sha256"
);

echo $verified;
```

把这段复制粘贴进 PHP，应该会看到 `$verified` 为 true。


说「请」。


随消息一起发到你服务器的，还有像下面这样的 HTTP 头：

```
content-digest: sha-256=:tFdB/ENGczHMlZMDb66pXoUi2d0OqH2iBHdnN/WV1mc=:
signature: sig1=:sIfmNsM/Q8iG6AJlne1IkZVjQSVFDEYIPsnoSOXQY+W3Eb4+SOn9o4J5SQmFOP+Jecjf3ioFwUdsrFjAGkUUOHPvSbNWkGKtNuGm+C6r3aI3JBCFGPqX3ITgZYV76CF7JJJ5hPGaG8YH/XdmxVIeFfD3M39FQCncMyyq7xJJvwKKP1mzS5s1vNQie8hbQ9owRjtqvoWcmM9GEYCUHNcMPLjZc+CBrj8sfBbNTYgIFI4UtirOaRJvYymxXjmXuzeVYxQujMjAjgobxQ8QFv0zlYsHk+gS5EYyafpJG9zmfCFSoF9+ZwqKNADmuADbISD9LZIH/bmkPoNXhxaeFPqYog==:
signature-input: sig1=("@method" "@target-uri" "content-digest");created=1787780262;keyid="https://mastodon.social/users/Edent#main-key"
```

`signature-input` 告诉你如何构造「Signature Base」（签名基串）。你要拼出一个文本字符串，按它指定的顺序放置各个组成部分，并用换行分隔：

```
"@method": POST
"@target-uri": https://example.viii.fi/inbox
"content-digest": sha-256=:tFdB/ENGczHMlZMDb66pXoUi2d0OqH2iBHdnN/WV1mc=:
"@signature-params": ("@method" "@target-uri" "content-digest");created=1787780262;keyid="https://mastodon.social/users/Edent#main-key"
```

其中 `@method` 是向你的服务器发送数据所用的 HTTP 方法（通常是 `GET` 或 `POST`），`@target-uri` 是消息被发往的 URL（通常就是你的 inbox）。

`publicKey` 稍微麻烦一点。如你所见，`signature-input` 以 `keyid="https://mastodon.social/users/Edent#main-key` 结尾。

如果你向那个 URL 发一个带签名的请求，会拿回一个 ActivityPub Actor 文档，大概长这样：

```json
{
  "@context": [
    "https://www.w3.org/ns/activitystreams",
    "https://w3id.org/security/v1",
  ],
  "id": "https://mastodon.social/users/Edent",
  "webfinger": "Edent@mastodon.social",
  "type": "Person",
  "name": "Terence Eden",
  "publicKey": {
    "id": "https://mastodon.social/users/Edent#main-key",
    "owner": "https://mastodon.social/users/Edent",
    "publicKeyPem": "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAsYMEs4waqk/6gaS+xn1T\nYygElTtNIFNkBcEdEBMaeoGVhyZiVKtSjJCS4z+X+394PKvcfSTcFILIt2GI2jOB\nHD0M2fFgxc8mmdSdCQkgEh9jF3bFI3kopDvzYf726iioYKlHXKpfPKvFt7EJgKH7\naCtS25NQkek3YUd6y3VBcT3R6Xhze9P3QNoZMIsFXklgXDKj+EllfbUqLf1vxt3s\nmD9ETxy2bJi9FheE0uY2WhARn49XAvwczM5Wzt+zqxVEtgpi5v2+ZZAVKhDnJkiC\nCCuI6hrSnKNIx/5mSlX0a0S5h5d03djrCkYsqmwelu01rhOXP2grsz4BXp0y2wrO\n3QIDAQAB\n-----END PUBLIC KEY-----\n"
  },
```

`publicKeyPem` 就是你要的字符串。不必把 `\n` 转成真正的换行。


还不止！到目前为止我们只验证了头部。这些头部可能是真的，却被贴到了一个伪造的正文上。

这就要回到请求头 `"content-digest": sha-256=:tFdB/ENGczHMlZMDb66pXoUi2d0OqH2iBHdnN/WV1mc=:`

它表示发送的消息正文的 Base64 编码 SHA256 哈希为 `tFdB/ENGczHMlZMDb66pXoUi2d0OqH2iBHdnN/WV1mc=`。

在 PHP 里自己计算内容摘要：

```php
$input = file_get_contents( "php://input" );
$digestCalculated = base64_encode(
	hash(
		algo: "sha256",
		data: $input,
		binary: true
	)
);
```

你的摘要和随头部一起发来的那个一致吗？不一致的话，就有鬼了。


步骤是：

1. 取回头部。
2. 取回正文。
3. 从请求头的 `content-digest` 中提取算法和哈希。
4. 用正文和 `content-digest` 里的算法计算你自己的哈希。
5. 你的哈希和发来的哈希一致吗？不一致就停止；一致就继续。
6. 从请求头的 `signature` 中提取 Base64 编码的签名。
7. 从请求头的 `signature-input` 中提取 signature-input 字符串。
8. 从 signature-input 字符串中提取 Signature Base 的顺序。
9. 构造 Signature Base。
10. 从 signature-input 字符串中提取 keyid。
11. 用 keyid 取回公钥。
12. 用 `openssl_verify()` 以 SHA256 对 Signature Base、Base64 解码后的签名和公钥做校验。

注意，[Mastodon *只*用 SHA256](https://docs.joinmastodon.org/spec/security/#http-message-signatures)。我觉得它应该明确说明用的是哪种算法，[我已经提了 issue](https://github.com/mastodon/mastodon/issues/29905#issuecomment-5440336919)。


下面是在 PHP 里的做法。请仔细阅读，因为其中有几处写死的假设。

```php
<?php

//	Validate the Digest.
//	It is the hash of the raw input string, in binary, encoded as base64.

//	The format is content-digest => <algorithm>=:<base64 encoded hash>:
$digestString = $headers["content-digest"];
//	The Base64 encoding may have multiple `=` at the end. So split this at the first `=`.
$digestData = explode( separator: "=", string: $digestString, limit: 2 );

//	Hashes are in lowercase, but have a `-` in their name.
//	This is not what hash_algos() expects.
$digestAlgorithm = str_replace( search: "-", replace: "", subject: $digestData[0] );

//	The hash is surrounded by `:` characters.
$digestHash = str_replace( search: ":", replace: "", subject: $digestData[1] );

//	Check if the hash algorithm is one known about to PHP.
//	If not, reject and record an error.
if ( !in_array( needle:$digestAlgorithm, haystack: hash_algos() ) ) {
	return false;
}

//	Manually calculate the digest based on the data sent.
$digestCalculated = base64_encode( hash( algo: $digestAlgorithm, data: $input, binary: true ) );

//	Does our calculation match what was sent?
if ( !( $digestCalculated == $digestHash ) ) {
	return false;
}

//	The signature format is signature => <signature name>=:<base64 encoded hash>:
$signatureString = $headers["signature"];
//	The Base64 encoding may have multiple `=` at the end. So split this at the first `=`.
$signatureData = explode( separator: "=", string: $signatureString, limit: 2 );
$signatureName = $signatureData[0];

//	The signature is surrounded by `:` characters.
$signatureB64 = str_replace( search: ":", replace: "", subject: $signatureData[1] );

//	The signature-input format is complicated!
$signatureInputString = $headers["signature-input"];

//	Get the parameters. Assume there is only one signature.
$signatureParamsString = explode( separator: "=", string: $signatureInputString, limit: 2 )[1];

//	Get the different elements of the signature.
$signatureInputData = explode( separator: ";", string: $signatureInputString );

//	Construct the data.
$signatureInput = [];
foreach( $signatureInputData as $signatureInputParts ) {
	$partsData = explode( separator: "=", string: $signatureInputParts );
	//	Strip quotes from keyid and parentheses from sig1.
	if ( "keyid" == $partsData[0] ) {
		$partsData[1] = str_replace( search: "\"", replace: "", subject: $partsData[1] );
	}
	
	if ( $signatureName == $partsData[0] ) {
		$partsData[1] = str_replace( search: ["(", ")"], replace: "", subject: $partsData[1] );
	}

	$signatureInput[ $partsData[0] ] = $partsData[1] ;
}

$signatureStructure = $signatureInput[$signatureName];
$signatureKeyID     = $signatureInput["keyid"];

//	Remove quotes.
$signatureStructure = str_replace( search: "\"", replace: "", subject: $signatureStructure );
$signatureStructureData = explode( separator: " ", string: $signatureStructure );

//	https://www.rfc-editor.org/info/rfc9421/#section-2.5
$signatureBase = "";
foreach ( $signatureStructureData as $signatureStructureParts ) {
	if ( "@method" == $signatureStructureParts ) {
		//	https://www.rfc-editor.org/info/rfc9421/#name-method
		$signatureBase .= "\"@method\": " . $_SERVER["REQUEST_METHOD"] . "\n";
	}
	if ( "@target-uri" == $signatureStructureParts ) {
		//	https://www.rfc-editor.org/info/rfc9421/#section-2.2.2
		//	Change the domain name to your own.
		$signatureBase .= "\"@target-uri\": https://EXAMPLE.COM" . $_SERVER["REQUEST_URI"] . "\n";
	}
	if ( "content-digest" == $signatureStructureParts ) {
		$signatureBase .= "\"content-digest\": $digestString\n";
	}
}

//	https://victoronsoftware.com/posts/http-message-signatures/#how-the-signature-is-created
$signatureBase .= "\"@signature-params\": $signatureParamsString";

//	Get the signing user's public key.
//	This is usually in the form `https://example.com/user/username#main-key`
//	This is to differentiate if the user has multiple keys.
//	This may need to be a signed request. You will need to write your own getDataFromURl() function to get the sending user's key.
$userData  = getDataFromURl( $signatureKeyID );
$publicKey = $userData["publicKey"]["publicKeyPem"];

//	Verify the request
$verified = openssl_verify(
	data:       $signatureBase,
	signature:  base64_decode( $signatureB64 ),
	public_key: $publicKey,
	algorithm:  $digestAlgorithm
);

//	Convert the result to boolean.
if ( $verified === 1 ) {
	$verified = true;
} elseif ( $verified === 0 ) {
	$verified = false;
} else {
	$verified = null;
}

return $verified;
```


- [RFC 9421 HTTP Message Signatures](https://www.rfc-editor.org/info/rfc9421/)
- [Understanding HTTP message signatures: A developer's guide](https://victoronsoftware.com/posts/http-message-signatures/)
- [Sign and verify HTTP messages (RFC 9421)](https://www.otoroshi.io/docs/tutorials/http-message-signatures-rfc9421/)
- [Verification of HTTP Message Signatures](https://darutk.medium.com/verification-of-http-message-signatures-501bbdc7dfec)
- [HTTP-Message-Signer in PHP](https://github.com/macgirvin/HTTP-Message-Signer)


本文的部分经费来自我为 NLnet NGI0 资助所做的工作。谢谢！

![NLnet 标志。](articles/a19/images/a19-001.webp)
